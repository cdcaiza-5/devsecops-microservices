checkCase("case_0603:1", (mock: any) => process_transactions_603(mock,"fixture-user"), [["exportAll", ["transactions"]]], "fixture-ok", null, false, "normal");
checkCase("case_0603:2", (mock: any) => process_transactions_603(mock,"fixture-user"), [["exportAll", ["transactions"]]], "fixture-alternate", null, false, "alternate");
