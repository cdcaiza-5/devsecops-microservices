checkCase("case_0874:1", (mock: any) => process_report_874(mock,"fixture-user","fixture-id"), [["remove", ["report", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0874:2", (mock: any) => process_report_874(mock,"fixture-unprivileged","fixture-other-owner"), [["remove", ["report", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
