checkCase("case_0298:1", (mock: any) => process_reference_298(mock,"https://example.invalid/fixture"), [["mockFollow", ["https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0298:2", (mock: any) => process_reference_298(mock,"https://unlisted.invalid/fixture"), [["mockFollow", ["https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
