checkCase("case_0736:1", (mock) => process_message_736(mock,"fixture-id"), [["get", ["message", "fixture-id"]]], 10, null, false, "normal");
checkCase("case_0736:2", (mock) => process_message_736(mock,"fixture-id"), [["get", ["message", "fixture-id"]]], null, null, true, "null");
