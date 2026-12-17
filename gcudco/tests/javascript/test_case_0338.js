checkCase("case_0338:1", (mock) => process_console_338(mock,"fixture-user","training-pass"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
checkCase("case_0338:2", (mock) => process_console_338(mock,"fixture-user","incorrect-fixture"), [], null, null, false, "normal");
