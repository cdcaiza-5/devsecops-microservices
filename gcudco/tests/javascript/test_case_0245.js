checkCase("case_0245:1", (mock) => process_audit_245("fixture-message"), [], null, "event: fixture-message", false, "normal");
checkCase("case_0245:2", (mock) => process_audit_245("first\nsecond"), [], null, "event: first\nsecond", false, "normal");
