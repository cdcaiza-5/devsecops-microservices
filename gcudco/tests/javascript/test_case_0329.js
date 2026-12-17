checkCase("case_0329:1", (mock) => process_widget_329("fixture-payload"), [], "<div>fixture-payload</div>", null, false, "normal");
checkCase("case_0329:2", (mock) => process_widget_329("<fixture>"), [], "<div><fixture></div>", null, false, "normal");
