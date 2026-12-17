checkCase("case_0771:1", (mock: any) => process_profile_771(mock,"fixture-payload"), [["save", ["profile", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0771:2", (mock: any) => process_profile_771(mock,"fixture-payload"), [["save", ["profile", "fixture-payload"]]], true, null, false, "throw");
