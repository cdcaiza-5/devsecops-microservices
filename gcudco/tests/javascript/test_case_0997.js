checkCase("case_0997:1", (mock) => process_portal_997(mock,"fixture-user","fixture-password"), [["verifyPassword", ["fixture-user", "fixture-password"]]], "fixture-ok", null, false, "normal");
checkCase("case_0997:2", (mock) => process_portal_997(mock,"fixture-user","fixture-password"), [["verifyPassword", ["fixture-user", "fixture-password"]]], "fixture-alternate", null, false, "alternate");
