checkCase("case_0894:1", (mock) => process_orders_894(mock,"fixture-value"), [["query", ["SELECT * FROM orders ORDER BY fixture-value"]]], "fixture-ok", null, false, "normal");
checkCase("case_0894:2", (mock) => process_orders_894(mock,"fixture_unknown"), [["query", ["SELECT * FROM orders ORDER BY fixture_unknown"]]], "fixture-ok", null, false, "normal");
