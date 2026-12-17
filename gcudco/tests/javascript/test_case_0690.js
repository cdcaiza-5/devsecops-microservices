checkCase("case_0690:1", (mock) => process_filter_690("fixture-value"), [], "<input value='fixture-value'>", null, false, "normal");
checkCase("case_0690:2", (mock) => process_filter_690("fixture'quote"), [], "<input value='fixture'quote'>", null, false, "normal");
