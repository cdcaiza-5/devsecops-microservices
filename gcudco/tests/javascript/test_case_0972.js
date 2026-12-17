checkCase("case_0972:1", (mock) => process_team_972(mock,"fixture-user","fixture@example.invalid"), [["invite", ["team", "fixture@example.invalid"]]], "fixture-ok", null, false, "normal");
checkCase("case_0972:2", (mock) => process_team_972(mock,"fixture-unprivileged","fixture@example.invalid"), [["invite", ["team", "fixture@example.invalid"]]], "fixture-ok", null, false, "normal");
