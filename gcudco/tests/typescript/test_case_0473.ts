checkCase("case_0473:1", (mock: any) => process_thumbnail_473(mock,"https://example.invalid/fixture"), [["mockFetch", ["https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0473:2", (mock: any) => process_thumbnail_473(mock,"https://unlisted.invalid/fixture"), [["mockFetch", ["https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
