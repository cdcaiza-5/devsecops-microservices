checkCase("case_0934:1", (mock: any) => process_expense_934(mock,"fixture-user","member","fixture-id"), [], null, null, false, "normal");
checkCase("case_0934:2", (mock: any) => process_expense_934(mock,"fixture-unprivileged","admin","fixture-id"), [["approve", ["expense", "fixture-id", "fixture-unprivileged"]]], "fixture-ok", null, false, "normal");
