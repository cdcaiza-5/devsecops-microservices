"""Partición 70/15/15 reproducible y manifiesto de conjuntos."""
from __future__ import annotations

from collections import defaultdict
from pathlib import Path

import numpy as np
import pandas as pd

SEED = 42
SPLITS = ("train", "val", "test")
SAFE_PROJECTS_PROVENANCE = "Proyectos open source (asumidos seguros)"
TRAIN_ONLY_PROVENANCE = {"Dataset profesor (muestra deduplicada)", SAFE_PROJECTS_PROVENANCE}


def tags(value: object) -> list[str]:
    return [tag.strip() for tag in str(value).split(";") if tag.strip()]


def is_train_only(data: pd.DataFrame) -> pd.Series:
    synthetic = data["synthetic"].astype(str).str.lower().isin({"true", "1"})
    teacher = data["provenance"].isin(TRAIN_ONLY_PROVENANCE)
    return synthetic | teacher


def group_stratified_split(
    public: pd.DataFrame, seed: int = SEED
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Divide filas públicas en 70/15/15 sin compartir split_group entre particiones."""
    if public.empty:
        raise ValueError("No hay filas públicas para dividir")
    rng = np.random.default_rng(seed)
    group_meta: list[tuple[str, str, int]] = []
    for group_key, frame in public.groupby("split_group", sort=True):
        provenance = str(frame["provenance"].iloc[0])
        language = str(frame["language"].iloc[0])
        vulnerable = frame[frame["label"] == "vulnerable"]
        if len(vulnerable):
            api_tag = next(
                (tags(x)[0] for x in vulnerable["api_categories"] if tags(x)), ""
            )
            owasp_tag = next(
                (tags(x)[0] for x in vulnerable["owasp_categories"] if tags(x)), ""
            )
            category_key = api_tag or owasp_tag or "vulnerable"
        else:
            category_key = "safe"
        group_meta.append(
            (str(group_key), f"{provenance}|{language}|{category_key}", len(frame))
        )

    by_stratum: dict[str, list[tuple[str, int]]] = defaultdict(list)
    for group_key, stratum, count in group_meta:
        by_stratum[stratum].append((group_key, count))

    split_groups: dict[str, set[str]] = {split: set() for split in SPLITS}
    ratios = {"train": 0.70, "val": 0.15, "test": 0.15}

    for stratum in sorted(by_stratum):
        items = list(by_stratum[stratum])
        order = rng.permutation(len(items))
        items = [items[index] for index in order]
        items.sort(key=lambda item: -item[1])
        total_rows = sum(count for _, count in items)
        counts = {split: 0 for split in SPLITS}
        for group_key, size in items:
            best_split = max(
                SPLITS,
                key=lambda split: (ratios[split] * total_rows - counts[split], ratios[split]),
            )
            split_groups[best_split].add(group_key)
            counts[best_split] += size

    if (
        split_groups["train"] & split_groups["val"]
        or split_groups["train"] & split_groups["test"]
        or split_groups["val"] & split_groups["test"]
    ):
        raise ValueError("Un split_group quedó en más de una partición")

    frames = []
    for split in SPLITS:
        frames.append(
            public[public["split_group"].isin(split_groups[split])].reset_index(drop=True)
        )
    return frames[0], frames[1], frames[2]


def build_split_manifest(data: pd.DataFrame, seed: int = SEED) -> pd.DataFrame:
    work = data.copy()
    work["split_group"] = (
        work["split_group"].astype(str).replace("", pd.NA).fillna(work["source_id"])
    )
    work["split_group"] = work["split_group"].astype(str).replace("", pd.NA).fillna(
        work["record_id"]
    )
    train_only = is_train_only(work)
    public = work[~train_only].reset_index(drop=True)
    train, validation, test = group_stratified_split(public, seed)

    mapping: dict[str, str] = {}
    for split, frame in (("train", train), ("val", validation), ("test", test)):
        mapping.update({str(record_id): split for record_id in frame["record_id"]})
    for record_id in work.loc[train_only, "record_id"]:
        mapping[str(record_id)] = "train"

    manifest = pd.DataFrame(
        {
            "record_id": work["record_id"].astype(str),
            "split": work["record_id"].astype(str).map(mapping),
        }
    )
    missing = manifest["split"].isna()
    if missing.any():
        raise ValueError(f"{int(missing.sum())} registros sin partición asignada")
    validate_splits(work, manifest)
    return manifest


def _merge_with_splits(data: pd.DataFrame, manifest: pd.DataFrame) -> pd.DataFrame:
    merged = data[["record_id", "code", "label", "language", "provenance", "split_group"]].merge(
        manifest, on="record_id", how="left", validate="one_to_one"
    )
    return merged


def validate_splits(data: pd.DataFrame, manifest: pd.DataFrame) -> dict[str, object]:
    if set(manifest.columns) != {"record_id", "split"}:
        raise ValueError("El manifiesto debe tener exactamente record_id y split")
    manifest = manifest.copy()
    manifest["record_id"] = manifest["record_id"].astype(str)
    if manifest["record_id"].duplicated().any():
        raise ValueError("record_id duplicado en el manifiesto")
    if set(manifest["split"]) - set(SPLITS):
        raise ValueError("Particiones desconocidas en el manifiesto")
    dataset_ids = set(data["record_id"].astype(str))
    manifest_ids = set(manifest["record_id"])
    if dataset_ids != manifest_ids:
        missing = len(dataset_ids - manifest_ids)
        extra = len(manifest_ids - dataset_ids)
        raise ValueError(
            f"El manifiesto no cubre el dataset (faltan={missing}, sobran={extra})"
        )

    merged = _merge_with_splits(data, manifest)
    if merged["split"].isna().any():
        raise ValueError("Hay registros sin partición")

    train_only_ids = set(data.loc[is_train_only(data), "record_id"].astype(str))
    train_only = merged["record_id"].isin(train_only_ids)
    if (merged.loc[train_only, "split"] != "train").any():
        raise ValueError("Filas sintéticas o del docente fuera de entrenamiento")

    split_per_code = merged.groupby("code")["split"].nunique()
    if (split_per_code > 1).any():
        leaked = int((split_per_code > 1).sum())
        raise ValueError(f"{leaked} códigos aparecen en más de una partición")

    counts = manifest["split"].value_counts().to_dict()
    total = len(manifest)
    proportions = {split: counts.get(split, 0) / total for split in SPLITS}
    return {
        "total": int(total),
        "counts": {split: int(counts.get(split, 0)) for split in SPLITS},
        "proportions": {split: round(float(value), 4) for split, value in proportions.items()},
        "codes_in_multiple_splits": 0,
        "train_only_records": int(train_only.sum()),
    }


def write_split_manifest(manifest: pd.DataFrame, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    manifest.sort_values("record_id").to_csv(path, index=False, encoding="utf-8")


def load_or_create_splits(
    data: pd.DataFrame,
    path: Path,
    seed: int = SEED,
    force: bool = False,
) -> pd.DataFrame:
    if path.is_file() and not force:
        manifest = pd.read_csv(path, dtype=str).fillna("")
        validate_splits(data, manifest)
        return manifest
    manifest = build_split_manifest(data, seed)
    write_split_manifest(manifest, path)
    validate_splits(data, manifest)
    return manifest


def split_frames(
    data: pd.DataFrame, manifest: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    merged = _merge_with_splits(data, manifest)
    frames = []
    for split in SPLITS:
        frame = data[
            data["record_id"].astype(str).isin(
                merged.loc[merged["split"] == split, "record_id"].astype(str)
            )
        ].reset_index(drop=True)
        frames.append(frame)
    return frames[0], frames[1], frames[2]
