checkCase("case_0969:1", (mock: any) => process_catalog_969(mock,"https://example.invalid/fixture"), [["mockImport", ["https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0969:2", (mock: any) => process_catalog_969(mock,"https://unlisted.invalid/fixture"), [["mockImport", ["https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
