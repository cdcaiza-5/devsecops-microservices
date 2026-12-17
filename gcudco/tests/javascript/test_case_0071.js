checkCase("case_0071:1", (mock) => process_products_71(mock,"fixture-value"), [["query", ["SELECT * FROM products WHERE label = 'fixture-value'"]]], "fixture-ok", null, false, "normal");
checkCase("case_0071:2", (mock) => process_products_71(mock,"O'Neil"), [["query", ["SELECT * FROM products WHERE label = 'O'Neil'"]]], "fixture-ok", null, false, "normal");
