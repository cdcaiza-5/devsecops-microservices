checkCase("case_0590:1", (mock: any) => process_access_590("fixture-message"), [], null, "event: fixture-message", false, "normal");
checkCase("case_0590:2", (mock: any) => process_access_590("first\nsecond"), [], null, "event: first\nsecond", false, "normal");
