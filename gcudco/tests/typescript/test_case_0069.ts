checkCase("case_0069:1", (mock: any) => process_theme_69(mock,"fixture-payload"), [["setConfig", ["theme", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0069:2", (mock: any) => process_theme_69(mock,"untrusted-fixture"), [["setConfig", ["theme", "untrusted-fixture"]]], "fixture-ok", null, false, "normal");
