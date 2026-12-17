checkCase("case_0795:1", (mock: any) => process_account_795(mock,"fixture-user","fixture-id"), [["remove", ["account", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0795:2", (mock: any) => process_account_795(mock,"fixture-unprivileged","fixture-other-owner"), [["remove", ["account", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
