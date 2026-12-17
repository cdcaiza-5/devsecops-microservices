checkCase("case_0501:1", (mock: any) => process_record_501(mock,"fixture-payload"), [["write", ["record", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0501:2", (mock: any) => process_record_501(mock,"fixture-payload"), [["write", ["record", "fixture-payload"]]], null, null, false, "throw");
