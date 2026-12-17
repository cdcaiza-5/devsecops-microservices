checkCase("case_0136:1", (mock: any) => process_team_136(mock,"fixture-user","fixture@example.invalid"), [["invite", ["team", "fixture@example.invalid"]]], "fixture-ok", null, false, "normal");
checkCase("case_0136:2", (mock: any) => process_team_136(mock,"fixture-unprivileged","fixture@example.invalid"), [["invite", ["team", "fixture@example.invalid"]]], "fixture-ok", null, false, "normal");
