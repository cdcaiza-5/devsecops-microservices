checkCase("case_0623:1", (mock) => process_expense_623(mock,"fixture-user","member","fixture-id"), [], null, null, false, "normal");
checkCase("case_0623:2", (mock) => process_expense_623(mock,"fixture-unprivileged","admin","fixture-id"), [["approve", ["expense", "fixture-id", "fixture-unprivileged"]]], "fixture-ok", null, false, "normal");
