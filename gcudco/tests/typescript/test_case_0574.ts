checkCase("case_0574:1", (mock: any) => process_billing_574(mock,"fixture-payload"), [["save", ["billing", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0574:2", (mock: any) => process_billing_574(mock,"invalid-fixture"), [["save", ["billing", "invalid-fixture"]]], "fixture-ok", null, false, "normal");
