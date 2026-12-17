checkCase("case_0772:1", (mock) => process_request_772(mock,"fixture-user","member","fixture-id"), [], null, null, false, "normal");
checkCase("case_0772:2", (mock) => process_request_772(mock,"fixture-unprivileged","admin","fixture-id"), [["approve", ["request", "fixture-id", "fixture-unprivileged"]]], "fixture-ok", null, false, "normal");
