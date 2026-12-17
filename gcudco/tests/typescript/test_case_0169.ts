checkCase("case_0169:1", (mock: any) => process_export_169(mock,"fixture-user","fixture-id"), [["download", ["export", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0169:2", (mock: any) => process_export_169(mock,"fixture-unprivileged","fixture-other-owner"), [["download", ["export", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
