checkCase("case_0529:1", (mock: any) => process_form_529(mock,"fixture-payload"), [["parse", ["fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0529:2", (mock: any) => process_form_529(mock,"fixture-payload"), [["parse", ["fixture-payload"]]], "Error: fixture-error", null, false, "throw");
