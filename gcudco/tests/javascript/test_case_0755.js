checkCase("case_0755:1", (mock) => process_signin_755(mock,"fixture-user","fixture-password"), [["verifyPassword", ["fixture-user", "fixture-password"]]], "fixture-ok", null, false, "normal");
checkCase("case_0755:2", (mock) => process_signin_755(mock,"fixture-user","fixture-password"), [["verifyPassword", ["fixture-user", "fixture-password"]]], "fixture-alternate", null, false, "alternate");
