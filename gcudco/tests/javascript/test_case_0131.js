checkCase("case_0131:1", (mock) => process_billing_131(mock,"fixture-payload"), [["save", ["billing", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0131:2", (mock) => process_billing_131(mock,"invalid-fixture"), [["save", ["billing", "invalid-fixture"]]], "fixture-ok", null, false, "normal");
