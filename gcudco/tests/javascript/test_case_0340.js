checkCase("case_0340:1", (mock) => process_unlock_340(mock,"fixture-user","fixture-password"), [["verifyPassword", ["fixture-user", "fixture-password"]]], "fixture-ok", null, false, "normal");
checkCase("case_0340:2", (mock) => process_unlock_340(mock,"fixture-user","fixture-password"), [["verifyPassword", ["fixture-user", "fixture-password"]]], "fixture-alternate", null, false, "alternate");
