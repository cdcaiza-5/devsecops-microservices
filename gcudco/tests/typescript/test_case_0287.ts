checkCase("case_0287:1", (mock: any) => process_resource_287(mock,"https://example.invalid/fixture"), [["mockFollow", ["https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0287:2", (mock: any) => process_resource_287(mock,"https://unlisted.invalid/fixture"), [["mockFollow", ["https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
