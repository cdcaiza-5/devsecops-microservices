checkCase("case_0333:1", (mock) => process_staff_333(mock,"fixture-user","fixture-password"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
checkCase("case_0333:2", (mock) => process_staff_333(mock,"fixture-user","incorrect-fixture"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
