checkCase("case_0650:1", (mock: any) => process_orders_650(mock,"fixture-value"), [["query", ["SELECT * FROM orders ORDER BY fixture-value"]]], "fixture-ok", null, false, "normal");
checkCase("case_0650:2", (mock: any) => process_orders_650(mock,"fixture_unknown"), [["query", ["SELECT * FROM orders ORDER BY fixture_unknown"]]], "fixture-ok", null, false, "normal");
