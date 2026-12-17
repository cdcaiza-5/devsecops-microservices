checkCase("case_0087:1", (mock: any) => process_products_87(mock,"fixture-value"), [["query", ["SELECT * FROM products WHERE label = 'fixture-value'"]]], "fixture-ok", null, false, "normal");
checkCase("case_0087:2", (mock: any) => process_products_87(mock,"O'Neil"), [["query", ["SELECT * FROM products WHERE label = 'O'Neil'"]]], "fixture-ok", null, false, "normal");
