checkCase("case_0985:1", (mock) => process_catalog_985(mock,"https://example.invalid/fixture"), [["mockImport", ["https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0985:2", (mock) => process_catalog_985(mock,"https://unlisted.invalid/fixture"), [["mockImport", ["https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
