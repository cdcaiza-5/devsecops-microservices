checkCase("case_0341:1", (mock: any) => process_login_341(mock,"fixture-user","fixture-password"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
checkCase("case_0341:2", (mock: any) => process_login_341(mock,"fixture-user","incorrect-fixture"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
