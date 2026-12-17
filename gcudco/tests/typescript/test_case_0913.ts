checkCase("case_0913:1", (mock: any) => process_preview_913(mock,"https://example.invalid/fixture"), [["mockFetch", ["https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0913:2", (mock: any) => process_preview_913(mock,"https://unlisted.invalid/fixture"), [["mockFetch", ["https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
