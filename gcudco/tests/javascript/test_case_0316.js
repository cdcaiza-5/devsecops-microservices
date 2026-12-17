checkCase("case_0316:1", (mock) => process_note_316(mock,"fixture-user","fixture-id"), [["remove", ["note", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0316:2", (mock) => process_note_316(mock,"fixture-unprivileged","fixture-other-owner"), [["remove", ["note", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
