checkCase("case_0421:1", (mock) => process_resource_421(mock,"https://example.invalid/fixture"), [["mockFollow", ["https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0421:2", (mock) => process_resource_421(mock,"https://unlisted.invalid/fixture"), [["mockFollow", ["https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
