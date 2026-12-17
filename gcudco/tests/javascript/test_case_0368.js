checkCase("case_0368:1", (mock) => process_reference_368(mock,"https://example.invalid/fixture"), [["mockFollow", ["https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0368:2", (mock) => process_reference_368(mock,"https://unlisted.invalid/fixture"), [["mockFollow", ["https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
