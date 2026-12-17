checkCase("case_0379:1", (mock: any) => process_policy_379(mock,"fixture-user","fixture-id"), [["remove", ["policy", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0379:2", (mock: any) => process_policy_379(mock,"fixture-unprivileged","fixture-other-owner"), [["remove", ["policy", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
