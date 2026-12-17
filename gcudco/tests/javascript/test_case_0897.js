checkCase("case_0897:1", (mock) => process_form_897(mock,"fixture-payload"), [["parse", ["fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0897:2", (mock) => process_form_897(mock,"fixture-payload"), [["parse", ["fixture-payload"]]], "Error: fixture-error", null, false, "throw");
