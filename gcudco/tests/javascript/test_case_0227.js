checkCase("case_0227:1", (mock) => process_messages_227(mock,"fixture-items"), [["batch", ["messages", "fixture-items"]]], "fixture-ok", null, false, "normal");
checkCase("case_0227:2", (mock) => process_messages_227(mock,"xxxxxxxxxxxx"), [["batch", ["messages", "xxxxxxxxxxxx"]]], "fixture-ok", null, false, "normal");
