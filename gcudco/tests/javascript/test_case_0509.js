checkCase("case_0509:1", (mock) => process_expense_509(mock,"fixture-user","fixture-id"), [["approve", ["expense", "fixture-id", "fixture-user"]]], "fixture-ok", null, false, "normal");
checkCase("case_0509:2", (mock) => process_expense_509(mock,"fixture-user","fixture-id"), [["approve", ["expense", "fixture-id", "fixture-user"]]], "fixture-alternate", null, false, "alternate");
