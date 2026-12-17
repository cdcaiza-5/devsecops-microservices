checkCase("case_0579:1", (mock) => process_import_579(mock,"fixture-payload"), [["parse", ["fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0579:2", (mock) => process_import_579(mock,"fixture-payload"), [["parse", ["fixture-payload"]]], "Error: fixture-error", null, false, "throw");
