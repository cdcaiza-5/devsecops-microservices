checkCase("case_0823:1", (mock) => process_audit_823(mock,"fixture-user"), [["exportAll", ["audit"]]], "fixture-ok", null, false, "normal");
checkCase("case_0823:2", (mock) => process_audit_823(mock,"fixture-unprivileged"), [["exportAll", ["audit"]]], "fixture-ok", null, false, "normal");
