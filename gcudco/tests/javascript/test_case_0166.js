checkCase("case_0166:1", (mock) => process_profile_166(mock,"fixture-payload"), [["save", ["profile", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0166:2", (mock) => process_profile_166(mock,"fixture-payload"), [["save", ["profile", "fixture-payload"]]], true, null, false, "throw");
