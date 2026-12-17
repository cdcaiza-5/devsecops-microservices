checkCase("case_0960:1", (mock: any) => process_update_960(mock,"fixture-payload","fixture-signature"), [["apply", ["update", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0960:2", (mock: any) => process_update_960(mock,"fixture-payload","invalid-fixture"), [["apply", ["update", "fixture-payload"]]], "fixture-ok", null, false, "normal");
