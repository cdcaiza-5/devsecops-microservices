checkCase("case_0685:1", (mock: any) => process_filter_685("fixture-value"), [], "<input value='fixture-value'>", null, false, "normal");
checkCase("case_0685:2", (mock: any) => process_filter_685("fixture'quote"), [], "<input value='fixture'quote'>", null, false, "normal");
