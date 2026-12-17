checkCase("case_0093:1", (mock: any) => process_comment_93("fixture-value"), [], "<p>fixture-value</p>", null, false, "normal");
checkCase("case_0093:2", (mock: any) => process_comment_93("<fixture>"), [], "<p><fixture></p>", null, false, "normal");
