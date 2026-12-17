checkCase("case_0560:1", (mock) => process_member_560(mock,"fixture-user","fixture-id"), [["getFull", ["member", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0560:2", (mock) => process_member_560(mock,"fixture-unprivileged","fixture-other-owner"), [["getFull", ["member", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
