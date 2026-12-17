checkCase("case_0252:1", (mock: any) => process_portal_252(mock,"fixture-user","training-pass"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
checkCase("case_0252:2", (mock: any) => process_portal_252(mock,"fixture-user","incorrect-fixture"), [], null, null, false, "normal");
