checkCase("case_0636:1", (mock) => process_records_636(mock,"fixture-items"), [["batch", ["records", "fixture-items"]]], "fixture-ok", null, false, "normal");
checkCase("case_0636:2", (mock) => process_records_636(mock,"xxxxxxxxxxxx"), [["batch", ["records", "xxxxxxxxxxxx"]]], "fixture-ok", null, false, "normal");
