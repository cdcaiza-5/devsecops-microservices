checkCase("case_0721:1", (mock) => process_policy_721(mock,"fixture-user","fixture-id"), [["remove", ["policy", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0721:2", (mock) => process_policy_721(mock,"fixture-unprivileged","fixture-other-owner"), [["remove", ["policy", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
