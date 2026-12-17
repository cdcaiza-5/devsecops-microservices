checkCase("case_0360:1", (mock) => process_signin_360(mock,"fixture-user","fixture-password"), [["verifyPassword", ["fixture-user", "fixture-password"]]], "fixture-ok", null, false, "normal");
checkCase("case_0360:2", (mock) => process_signin_360(mock,"fixture-user","fixture-password"), [["verifyPassword", ["fixture-user", "fixture-password"]]], "fixture-alternate", null, false, "alternate");
