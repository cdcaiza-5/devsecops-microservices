checkCase("case_0289:1", (mock) => process_account_289(mock,"fixture-user","fixture-id"), [["remove", ["account", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0289:2", (mock) => process_account_289(mock,"fixture-unprivileged","fixture-other-owner"), [["remove", ["account", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
