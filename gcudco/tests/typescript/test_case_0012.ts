checkCase("case_0012:1", (mock: any) => process_announcement_12(mock,"fixture-user","fixture-id"), [["remove", ["announcement", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0012:2", (mock: any) => process_announcement_12(mock,"fixture-unprivileged","fixture-other-owner"), [["remove", ["announcement", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
