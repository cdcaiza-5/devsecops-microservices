checkCase("case_0300:1", (mock: any) => process_widget_300("fixture-payload"), [], "<div>fixture-payload</div>", null, false, "normal");
checkCase("case_0300:2", (mock: any) => process_widget_300("<fixture>"), [], "<div><fixture></div>", null, false, "normal");
