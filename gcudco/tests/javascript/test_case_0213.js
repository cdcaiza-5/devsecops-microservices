checkCase("case_0213:1", (mock) => process_logout_213(mock,"fixture-session"), [["redirect", ["logout"]]], "fixture-ok", null, false, "normal");
checkCase("case_0213:2", (mock) => process_logout_213(mock,"fixture-session"), [["redirect", ["logout"]]], "fixture-alternate", null, false, "alternate");
