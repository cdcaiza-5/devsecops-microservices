checkCase("case_0952:1", (mock) => process_attachment_952(mock,"fixture.txt"), [["read", ["fixtures/fixture.txt"]]], "fixture-ok", null, false, "normal");
checkCase("case_0952:2", (mock) => process_attachment_952(mock,"unlisted-fixture.txt"), [["read", ["fixtures/unlisted-fixture.txt"]]], "fixture-ok", null, false, "normal");
