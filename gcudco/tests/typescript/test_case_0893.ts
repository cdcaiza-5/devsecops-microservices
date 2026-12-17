checkCase("case_0893:1", (mock: any) => process_session_893(mock,"fixture-user","fixture-password"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
checkCase("case_0893:2", (mock: any) => process_session_893(mock,"fixture-user","incorrect-fixture"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
