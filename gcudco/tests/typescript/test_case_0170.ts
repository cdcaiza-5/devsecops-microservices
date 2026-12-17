checkCase("case_0170:1", (mock: any) => process_categories_170(mock,"fixture-value"), [["query", ["SELECT * FROM categories WHERE name LIKE '%fixture-value%'"]]], "fixture-ok", null, false, "normal");
checkCase("case_0170:2", (mock: any) => process_categories_170(mock,"O'Neil"), [["query", ["SELECT * FROM categories WHERE name LIKE '%O'Neil%'"]]], "fixture-ok", null, false, "normal");
