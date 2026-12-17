checkCase("case_0507:1", (mock: any) => process_partner_507("fixture-payload"), [], "<div>fixture-payload</div>", null, false, "normal");
checkCase("case_0507:2", (mock: any) => process_partner_507("<fixture>"), [], "<div><fixture></div>", null, false, "normal");
