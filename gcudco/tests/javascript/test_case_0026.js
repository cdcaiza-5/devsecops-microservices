checkCase("case_0026:1", (mock) => process_export_26(mock,"fixture-user","fixture-id"), [["download", ["export", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0026:2", (mock) => process_export_26(mock,"fixture-unprivileged","fixture-other-owner"), [["download", ["export", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
