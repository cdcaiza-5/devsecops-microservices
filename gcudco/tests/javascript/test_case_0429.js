checkCase("case_0429:1", (mock) => process_portal_429(mock,"fixture-user","training-pass"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
checkCase("case_0429:2", (mock) => process_portal_429(mock,"fixture-user","incorrect-fixture"), [], null, null, false, "normal");
