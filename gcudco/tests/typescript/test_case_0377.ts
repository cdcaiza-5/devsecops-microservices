checkCase("case_0377:1", (mock: any) => process_mobile_377(mock,"fixture-token"), [["lookupSession", ["fixture-token"]]], "fixture-ok", null, false, "normal");
checkCase("case_0377:2", (mock: any) => process_mobile_377(mock,"expired-fixture"), [["lookupSession", ["expired-fixture"]]], "fixture-ok", null, false, "normal");
