#!/usr/bin/env bash
# Aplica ci/rulesets/*.json al repositorio: actualiza el ruleset con el mismo
# nombre o lo crea si no existe. No toca rulesets que no estén en esos archivos.
# Requiere gh con una sesión de administrador del repositorio.
#
#   ci/apply-rulesets.sh [owner/repo]
set -euo pipefail

repo=${1:-$(gh repo view --json nameWithOwner --jq .nameWithOwner)}
dir=$(dirname "$0")/rulesets

existing=$(gh api "repos/$repo/rulesets?per_page=100")
for file in "$dir"/*.json; do
  name=$(jq -r .name "$file")
  id=$(jq -r --arg name "$name" '.[] | select(.name == $name) | .id' <<< "$existing")
  if [ -n "$id" ]; then
    gh api --method PUT "repos/$repo/rulesets/$id" --input "$file" > /dev/null
    echo "actualizado: $name ($id)"
  else
    id=$(gh api --method POST "repos/$repo/rulesets" --input "$file" --jq .id)
    echo "creado: $name ($id)"
  fi
done
