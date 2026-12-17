checkCase("case_0249:1", (mock) => process_session_249(mock,"fixture-user","fixture-password"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
checkCase("case_0249:2", (mock) => process_session_249(mock,"fixture-user","incorrect-fixture"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
