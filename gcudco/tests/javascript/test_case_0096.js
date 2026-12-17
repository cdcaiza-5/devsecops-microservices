checkCase("case_0096:1", (mock) => process_marketplace_96(mock,"fixture-user",10), [["checkout", ["marketplace", "fixture-user", 10]]], "fixture-ok", null, false, "normal");
checkCase("case_0096:2", (mock) => process_marketplace_96(mock,"fixture-user",1), [["checkout", ["marketplace", "fixture-user", 1]]], "fixture-ok", null, false, "normal");
