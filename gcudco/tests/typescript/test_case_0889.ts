checkCase("case_0889:1", (mock: any) => process_expense_889(mock,"fixture-user","fixture-id"), [["approve", ["expense", "fixture-id", "fixture-user"]]], "fixture-ok", null, false, "normal");
checkCase("case_0889:2", (mock: any) => process_expense_889(mock,"fixture-user","fixture-id"), [["approve", ["expense", "fixture-id", "fixture-user"]]], "fixture-alternate", null, false, "alternate");
