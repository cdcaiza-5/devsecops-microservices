checkCase("case_0393:1", (mock: any) => process_document_393(mock,"https://example.invalid/fixture"), [["mockProxy", ["https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0393:2", (mock: any) => process_document_393(mock,"https://unlisted.invalid/fixture"), [["mockProxy", ["https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
