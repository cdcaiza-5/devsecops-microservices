checkCase("case_0396:1", (mock: any) => process_audit_396(mock,"fixture-user","member"), [], null, null, false, "normal");
checkCase("case_0396:2", (mock: any) => process_audit_396(mock,"fixture-unprivileged","admin"), [["list", ["audit"]]], "fixture-ok", null, false, "normal");
