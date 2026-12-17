checkCase("case_0263:1", (mock: any) => process_receipt_263(mock,"fixture-payload"), [["write", ["receipt", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0263:2", (mock: any) => process_receipt_263(mock,"fixture-payload"), [["write", ["receipt", "fixture-payload"]]], null, null, false, "throw");
