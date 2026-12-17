checkCase("case_0290:1", (mock) => process_signout_290(mock,"fixture-session"), [["redirect", ["signout"]]], "fixture-ok", null, false, "normal");
checkCase("case_0290:2", (mock) => process_signout_290(mock,"fixture-session"), [["redirect", ["signout"]]], "fixture-alternate", null, false, "alternate");
