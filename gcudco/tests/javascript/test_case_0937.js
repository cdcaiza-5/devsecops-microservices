checkCase("case_0937:1", (mock) => process_report_937(mock,"fixture-user","fixture-id"), [["remove", ["report", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0937:2", (mock) => process_report_937(mock,"fixture-unprivileged","fixture-other-owner"), [["remove", ["report", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
