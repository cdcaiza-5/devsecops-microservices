checkCase("case_0896:1", (mock) => process_theme_896(mock,"fixture-payload"), [["setConfig", ["theme", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0896:2", (mock) => process_theme_896(mock,"untrusted-fixture"), [["setConfig", ["theme", "untrusted-fixture"]]], "fixture-ok", null, false, "normal");
