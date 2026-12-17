checkCase("case_0167:1", (mock: any) => process_export_167(mock,"fixture.txt"), [["read", ["fixtures/fixture.txt"]]], "fixture-ok", null, false, "normal");
checkCase("case_0167:2", (mock: any) => process_export_167(mock,"unlisted-fixture.txt"), [["read", ["fixtures/unlisted-fixture.txt"]]], "fixture-ok", null, false, "normal");
