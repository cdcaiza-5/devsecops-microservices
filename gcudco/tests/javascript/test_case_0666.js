checkCase("case_0666:1", (mock) => process_template_666(mock,"fixture-artifact"), [["importData", ["template", "fixture-artifact"]]], "fixture-ok", null, false, "normal");
checkCase("case_0666:2", (mock) => process_template_666(mock,"unsigned-fixture"), [["importData", ["template", "unsigned-fixture"]]], "fixture-ok", null, false, "normal");
