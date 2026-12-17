checkCase("case_0990:1", (mock) => process_export_990(mock,"fixture.txt"), [["read", ["fixtures/fixture.txt"]]], "fixture-ok", null, false, "normal");
checkCase("case_0990:2", (mock) => process_export_990(mock,"unlisted-fixture.txt"), [["read", ["fixtures/unlisted-fixture.txt"]]], "fixture-ok", null, false, "normal");
