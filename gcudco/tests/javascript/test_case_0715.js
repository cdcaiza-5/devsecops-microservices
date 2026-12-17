checkCase("case_0715:1", (mock) => process_comment_715("fixture-value"), [], "<p>fixture-value</p>", null, false, "normal");
checkCase("case_0715:2", (mock) => process_comment_715("<fixture>"), [], "<p><fixture></p>", null, false, "normal");
