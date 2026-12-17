checkCase("case_0018:1", (mock: any) => process_attachment_18(mock,"fixture-user","fixture-id"), [["remove", ["attachment", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0018:2", (mock: any) => process_attachment_18(mock,"fixture-unprivileged","fixture-other-owner"), [["remove", ["attachment", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
