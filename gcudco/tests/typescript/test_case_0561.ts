checkCase("case_0561:1", (mock: any) => process_profile_561(mock,"fixture-tenant"), [["all", ["profile"]]], "fixture-ok", null, false, "normal");
checkCase("case_0561:2", (mock: any) => process_profile_561(mock,"fixture-other-tenant"), [["all", ["profile"]]], "fixture-ok", null, false, "normal");
