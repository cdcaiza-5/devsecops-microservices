checkCase("case_0959:1", (mock: any) => process_web_959(mock,"fixture-token"), [["lookupSession", ["fixture-token"]]], "fixture-ok", null, false, "normal");
checkCase("case_0959:2", (mock: any) => process_web_959(mock,"expired-fixture"), [["lookupSession", ["expired-fixture"]]], "fixture-ok", null, false, "normal");
