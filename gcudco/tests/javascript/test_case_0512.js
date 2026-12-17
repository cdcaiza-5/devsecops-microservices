checkCase("case_0512:1", (mock) => process_search_512("fixture-value"), [], "<input value='fixture-value'>", null, false, "normal");
checkCase("case_0512:2", (mock) => process_search_512("fixture'quote"), [], "<input value='fixture'quote'>", null, false, "normal");
