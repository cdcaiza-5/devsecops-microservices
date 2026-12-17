checkCase("case_0842:1", (mock) => process_mobile_842(mock,"fixture-token"), [["lookupSession", ["fixture-token"]]], "fixture-ok", null, false, "normal");
checkCase("case_0842:2", (mock) => process_mobile_842(mock,"expired-fixture"), [["lookupSession", ["expired-fixture"]]], "fixture-ok", null, false, "normal");
