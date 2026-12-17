checkCase("case_0924:1", (mock: any) => process_request_924(mock,"fixture-user","member","fixture-id"), [], null, null, false, "normal");
checkCase("case_0924:2", (mock: any) => process_request_924(mock,"fixture-unprivileged","admin","fixture-id"), [["approve", ["request", "fixture-id", "fixture-unprivileged"]]], "fixture-ok", null, false, "normal");
