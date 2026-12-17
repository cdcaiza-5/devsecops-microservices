checkCase("case_0408:1", (mock) => process_profile_408(mock,"fixture-tenant"), [["all", ["profile"]]], "fixture-ok", null, false, "normal");
checkCase("case_0408:2", (mock) => process_profile_408(mock,"fixture-other-tenant"), [["all", ["profile"]]], "fixture-ok", null, false, "normal");
