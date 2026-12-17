checkCase("case_0121:1", (mock) => process_receipt_121(mock,"fixture-payload"), [["write", ["receipt", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0121:2", (mock) => process_receipt_121(mock,"fixture-payload"), [["write", ["receipt", "fixture-payload"]]], null, null, false, "throw");
