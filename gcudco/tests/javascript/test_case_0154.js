checkCase("case_0154:1", (mock) => process_partner_154("fixture-payload"), [], "<div>fixture-payload</div>", null, false, "normal");
checkCase("case_0154:2", (mock) => process_partner_154("<fixture>"), [], "<div><fixture></div>", null, false, "normal");
