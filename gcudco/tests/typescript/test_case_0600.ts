checkCase("case_0600:1", (mock: any) => process_search_600("fixture-value"), [], "<input value='fixture-value'>", null, false, "normal");
checkCase("case_0600:2", (mock: any) => process_search_600("fixture'quote"), [], "<input value='fixture'quote'>", null, false, "normal");
