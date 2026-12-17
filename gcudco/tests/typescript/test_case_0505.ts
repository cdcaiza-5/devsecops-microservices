checkCase("case_0505:1", (mock: any) => process_books_505(mock,"fixture-value"), [["query", ["SELECT * FROM books WHERE label = 'fixture-value'"]]], "fixture-ok", null, false, "normal");
checkCase("case_0505:2", (mock: any) => process_books_505(mock,"O'Neil"), [["query", ["SELECT * FROM books WHERE label = 'O'Neil'"]]], "fixture-ok", null, false, "normal");
