checkCase("case_0657:1", (mock) => process_update_657(mock,"fixture-payload","fixture-signature"), [["apply", ["update", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0657:2", (mock) => process_update_657(mock,"fixture-payload","invalid-fixture"), [["apply", ["update", "fixture-payload"]]], "fixture-ok", null, false, "normal");
