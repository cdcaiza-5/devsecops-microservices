checkCase("case_0718:1", (mock) => process_preview_718(mock,"https://example.invalid/fixture"), [["mockFetch", ["https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0718:2", (mock) => process_preview_718(mock,"https://unlisted.invalid/fixture"), [["mockFetch", ["https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
