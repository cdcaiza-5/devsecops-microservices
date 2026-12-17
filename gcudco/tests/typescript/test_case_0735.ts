checkCase("case_0735:1", (mock: any) => process_signout_735(mock,"fixture-session"), [["redirect", ["signout"]]], "fixture-ok", null, false, "normal");
checkCase("case_0735:2", (mock: any) => process_signout_735(mock,"fixture-session"), [["redirect", ["signout"]]], "fixture-alternate", null, false, "alternate");
