checkCase("case_0774:1", (mock: any) => process_feed_774(mock,"https://example.invalid/fixture"), [["mockImport", ["https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0774:2", (mock: any) => process_feed_774(mock,"https://unlisted.invalid/fixture"), [["mockImport", ["https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
