checkCase("case_0122:1", (mock: any) => process_console_122(mock,"fixture-user","training-pass"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
checkCase("case_0122:2", (mock: any) => process_console_122(mock,"fixture-user","incorrect-fixture"), [], null, null, false, "normal");
