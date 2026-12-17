checkCase("case_0634:1", (mock) => process_auth_634(mock,"fixture-user","fixture-password"), [["verifyPassword", ["fixture-user", "fixture-password"]]], "fixture-ok", null, false, "normal");
checkCase("case_0634:2", (mock) => process_auth_634(mock,"fixture-user","fixture-password"), [["verifyPassword", ["fixture-user", "fixture-password"]]], "fixture-alternate", null, false, "alternate");
