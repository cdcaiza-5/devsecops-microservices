checkCase("case_0003:1", (mock) => process_authors_3(mock,"fixture-value"), [["query", ["SELECT * FROM authors WHERE name LIKE '%fixture-value%'"]]], "fixture-ok", null, false, "normal");
checkCase("case_0003:2", (mock) => process_authors_3(mock,"O'Neil"), [["query", ["SELECT * FROM authors WHERE name LIKE '%O'Neil%'"]]], "fixture-ok", null, false, "normal");
