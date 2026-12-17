checkCase("case_0654:1", (mock: any) => process_comment_654(mock,"fixture-id"), [["get", ["comment", "fixture-id"]]], 10, null, false, "normal");
checkCase("case_0654:2", (mock: any) => process_comment_654(mock,"fixture-id"), [["get", ["comment", "fixture-id"]]], null, null, true, "null");
