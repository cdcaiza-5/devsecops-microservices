checkCase("case_0698:1", (mock) => process_categories_698(mock,"fixture-value"), [["query", ["SELECT * FROM categories WHERE name LIKE '%fixture-value%'"]]], "fixture-ok", null, false, "normal");
checkCase("case_0698:2", (mock) => process_categories_698(mock,"O'Neil"), [["query", ["SELECT * FROM categories WHERE name LIKE '%O'Neil%'"]]], "fixture-ok", null, false, "normal");
