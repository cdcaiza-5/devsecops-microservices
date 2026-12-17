checkCase("case_0420:1", (mock: any) => process_audit_420(mock,"fixture-user"), [["exportAll", ["audit"]]], "fixture-ok", null, false, "normal");
checkCase("case_0420:2", (mock: any) => process_audit_420(mock,"fixture-unprivileged"), [["exportAll", ["audit"]]], "fixture-ok", null, false, "normal");
