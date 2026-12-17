checkCase("case_0052:1", (mock) => process_feed_52(mock,"https://example.invalid/fixture"), [["mockImport", ["https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0052:2", (mock) => process_feed_52(mock,"https://unlisted.invalid/fixture"), [["mockImport", ["https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
