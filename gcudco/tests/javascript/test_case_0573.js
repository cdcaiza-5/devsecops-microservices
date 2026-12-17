checkCase("case_0573:1", (mock) => process_record_573(mock,"fixture-payload"), [["write", ["record", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0573:2", (mock) => process_record_573(mock,"fixture-payload"), [["write", ["record", "fixture-payload"]]], null, null, false, "throw");
