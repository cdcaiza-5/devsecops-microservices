checkCase("case_0061:1", (mock: any) => process_import_61(mock,"fixture-payload"), [["parse", ["fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0061:2", (mock: any) => process_import_61(mock,"fixture-payload"), [["parse", ["fixture-payload"]]], "Error: fixture-error", null, false, "throw");
