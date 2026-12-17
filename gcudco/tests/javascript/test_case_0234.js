checkCase("case_0234:1", (mock) => process_books_234(mock,"fixture-value"), [["query", ["SELECT * FROM books WHERE label = 'fixture-value'"]]], "fixture-ok", null, false, "normal");
checkCase("case_0234:2", (mock) => process_books_234(mock,"O'Neil"), [["query", ["SELECT * FROM books WHERE label = 'O'Neil'"]]], "fixture-ok", null, false, "normal");
