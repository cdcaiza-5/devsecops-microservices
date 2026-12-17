checkCase("case_0807:1", (mock: any) => process_expense_807(mock,"fixture-user","fixture-id",true), [["setField", ["expense", "fixture-id", "approved", true]]], "fixture-ok", null, false, "normal");
checkCase("case_0807:2", (mock: any) => process_expense_807(mock,"fixture-user","fixture-id",true), [["setField", ["expense", "fixture-id", "approved", true]]], "fixture-ok", null, false, "normal");
