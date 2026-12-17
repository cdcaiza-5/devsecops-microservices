checkCase("case_0673:1", (mock) => process_audit_673(mock,"fixture-user","member"), [], null, null, false, "normal");
checkCase("case_0673:2", (mock) => process_audit_673(mock,"fixture-unprivileged","admin"), [["list", ["audit"]]], "fixture-ok", null, false, "normal");
