checkCase("case_0134:1", (mock: any) => process_feed_134(mock,"fixture-payload"), [["parse", ["fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0134:2", (mock: any) => process_feed_134(mock,"xxxxxxxxxxxx"), [["parse", ["xxxxxxxxxxxx"]]], "fixture-ok", null, false, "normal");
