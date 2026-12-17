checkCase("case_0319:1", (mock: any) => process_attachment_319(mock,"fixture.txt"), [["read", ["fixtures/fixture.txt"]]], "fixture-ok", null, false, "normal");
checkCase("case_0319:2", (mock: any) => process_attachment_319(mock,"unlisted-fixture.txt"), [["read", ["fixtures/unlisted-fixture.txt"]]], "fixture-ok", null, false, "normal");
