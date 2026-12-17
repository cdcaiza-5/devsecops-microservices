checkCase("case_0102:1", (mock: any) => process_module_102(mock,"fixture-report"), [["publish", ["module"]]], "fixture-ok", null, false, "normal");
checkCase("case_0102:2", (mock: any) => process_module_102(mock,"failed-fixture"), [["publish", ["module"]]], "fixture-ok", null, false, "normal");
