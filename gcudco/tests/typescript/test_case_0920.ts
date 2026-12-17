checkCase("case_0920:1", (mock: any) => process_note_920(mock,"fixture-user","fixture-id"), [["remove", ["note", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0920:2", (mock: any) => process_note_920(mock,"fixture-unprivileged","fixture-other-owner"), [["remove", ["note", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
