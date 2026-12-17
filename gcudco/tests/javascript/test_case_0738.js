checkCase("case_0738:1", (mock) => process_announcement_738(mock,"fixture-user","fixture-id"), [["remove", ["announcement", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0738:2", (mock) => process_announcement_738(mock,"fixture-unprivileged","fixture-other-owner"), [["remove", ["announcement", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
