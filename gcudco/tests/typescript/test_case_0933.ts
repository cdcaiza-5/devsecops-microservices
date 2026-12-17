checkCase("case_0933:1", (mock: any) => process_messages_933(mock,"fixture-items"), [["batch", ["messages", "fixture-items"]]], "fixture-ok", null, false, "normal");
checkCase("case_0933:2", (mock: any) => process_messages_933(mock,"xxxxxxxxxxxx"), [["batch", ["messages", "xxxxxxxxxxxx"]]], "fixture-ok", null, false, "normal");
