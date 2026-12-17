checkCase("case_0443:1", (mock) => process_record_443(mock,"fixture-user","fixture-id"), [["remove", ["record", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0443:2", (mock) => process_record_443(mock,"fixture-user","fixture-id"), [["remove", ["record", "fixture-id"]]], "fixture-alternate", null, false, "alternate");
