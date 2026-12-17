checkCase("case_0148:1", (mock) => process_web_148(mock,"fixture-token"), [["lookupSession", ["fixture-token"]]], "fixture-ok", null, false, "normal");
checkCase("case_0148:2", (mock) => process_web_148(mock,"expired-fixture"), [["lookupSession", ["expired-fixture"]]], "fixture-ok", null, false, "normal");
