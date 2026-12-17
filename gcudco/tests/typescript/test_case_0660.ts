checkCase("case_0660:1", (mock: any) => process_items_660(mock,"fixture-value"), [["query", ["SELECT * FROM items ORDER BY fixture-value"]]], "fixture-ok", null, false, "normal");
checkCase("case_0660:2", (mock: any) => process_items_660(mock,"fixture_unknown"), [["query", ["SELECT * FROM items ORDER BY fixture_unknown"]]], "fixture-ok", null, false, "normal");
