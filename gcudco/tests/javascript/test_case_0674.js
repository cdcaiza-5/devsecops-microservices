checkCase("case_0674:1", (mock) => process_expense_674(mock,"fixture-user","fixture-id",true), [["setField", ["expense", "fixture-id", "approved", true]]], "fixture-ok", null, false, "normal");
checkCase("case_0674:2", (mock) => process_expense_674(mock,"fixture-user","fixture-id",true), [["setField", ["expense", "fixture-id", "approved", true]]], "fixture-ok", null, false, "normal");
