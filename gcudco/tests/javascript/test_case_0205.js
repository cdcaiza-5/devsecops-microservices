checkCase("case_0205:1", (mock) => process_items_205(mock,"fixture-value"), [["query", ["SELECT * FROM items ORDER BY fixture-value"]]], "fixture-ok", null, false, "normal");
checkCase("case_0205:2", (mock) => process_items_205(mock,"fixture_unknown"), [["query", ["SELECT * FROM items ORDER BY fixture_unknown"]]], "fixture-ok", null, false, "normal");
