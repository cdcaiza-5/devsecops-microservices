checkCase("case_0612:1", (mock) => process_feed_612(mock,"fixture-payload"), [["parse", ["fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0612:2", (mock) => process_feed_612(mock,"xxxxxxxxxxxx"), [["parse", ["xxxxxxxxxxxx"]]], "fixture-ok", null, false, "normal");
