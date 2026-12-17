checkCase("case_0318:1", (mock: any) => process_member_318(mock,"fixture-user","fixture-id"), [["getFull", ["member", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0318:2", (mock: any) => process_member_318(mock,"fixture-unprivileged","fixture-other-owner"), [["getFull", ["member", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
