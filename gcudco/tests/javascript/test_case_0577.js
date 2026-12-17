checkCase("case_0577:1", (mock) => process_attachment_577(mock,"fixture-user","fixture-id"), [["remove", ["attachment", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0577:2", (mock) => process_attachment_577(mock,"fixture-unprivileged","fixture-other-owner"), [["remove", ["attachment", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
