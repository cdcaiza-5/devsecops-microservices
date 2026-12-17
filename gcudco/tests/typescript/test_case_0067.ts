checkCase("case_0067:1", (mock: any) => process_audit_67("fixture-message"), [], null, "event: fixture-message", false, "normal");
checkCase("case_0067:2", (mock: any) => process_audit_67("first\nsecond"), [], null, "event: first\nsecond", false, "normal");
