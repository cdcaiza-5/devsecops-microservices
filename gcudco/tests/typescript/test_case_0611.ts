checkCase("case_0611:1", (mock: any) => process_message_611(mock,"fixture-id"), [["get", ["message", "fixture-id"]]], 10, null, false, "normal");
checkCase("case_0611:2", (mock: any) => process_message_611(mock,"fixture-id"), [["get", ["message", "fixture-id"]]], null, null, true, "null");
