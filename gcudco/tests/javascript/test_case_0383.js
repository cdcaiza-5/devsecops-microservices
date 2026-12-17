checkCase("case_0383:1", (mock) => process_thumbnail_383(mock,"https://example.invalid/fixture"), [["mockFetch", ["https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0383:2", (mock) => process_thumbnail_383(mock,"https://unlisted.invalid/fixture"), [["mockFetch", ["https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
