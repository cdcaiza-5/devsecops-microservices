checkCase("case_0941:1", (mock) => process_transactions_941(mock,"fixture-user"), [["exportAll", ["transactions"]]], "fixture-ok", null, false, "normal");
checkCase("case_0941:2", (mock) => process_transactions_941(mock,"fixture-user"), [["exportAll", ["transactions"]]], "fixture-alternate", null, false, "alternate");
