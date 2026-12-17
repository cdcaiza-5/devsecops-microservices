checkCase("case_0800:1", (mock) => process_access_800("fixture-message"), [], null, "event: fixture-message", false, "normal");
checkCase("case_0800:2", (mock) => process_access_800("first\nsecond"), [], null, "event: first\nsecond", false, "normal");
