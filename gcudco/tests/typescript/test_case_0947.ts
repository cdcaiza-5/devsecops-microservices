checkCase("case_0947:1", (mock: any) => process_authors_947(mock,"fixture-value"), [["query", ["SELECT * FROM authors WHERE name LIKE '%fixture-value%'"]]], "fixture-ok", null, false, "normal");
checkCase("case_0947:2", (mock: any) => process_authors_947(mock,"O'Neil"), [["query", ["SELECT * FROM authors WHERE name LIKE '%O'Neil%'"]]], "fixture-ok", null, false, "normal");
