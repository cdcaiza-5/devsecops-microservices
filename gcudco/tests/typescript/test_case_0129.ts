checkCase("case_0129:1", (mock: any) => process_member_129(mock,"fixture-user","fixture-password"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
checkCase("case_0129:2", (mock: any) => process_member_129(mock,"fixture-user","incorrect-fixture"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
