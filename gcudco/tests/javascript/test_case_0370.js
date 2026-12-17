checkCase("case_0370:1", (mock) => process_comment_370(mock,"fixture-id"), [["get", ["comment", "fixture-id"]]], 10, null, false, "normal");
checkCase("case_0370:2", (mock) => process_comment_370(mock,"fixture-id"), [["get", ["comment", "fixture-id"]]], null, null, true, "null");
