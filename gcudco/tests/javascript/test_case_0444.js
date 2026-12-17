checkCase("case_0444:1", (mock) => process_import_444(mock,"fixture-payload"), [["parse", ["fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0444:2", (mock) => process_import_444(mock,"xxxxxxxxxxxx"), [["parse", ["xxxxxxxxxxxx"]]], "fixture-ok", null, false, "normal");
