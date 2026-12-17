checkCase("case_0208:1", (mock) => process_description_208("fixture-value"), [], "<p>fixture-value</p>", null, false, "normal");
checkCase("case_0208:2", (mock) => process_description_208("<fixture>"), [], "<p><fixture></p>", null, false, "normal");
