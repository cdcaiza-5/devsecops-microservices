checkCase("case_0041:1", (mock: any) => process_order_41(mock,"fixture-tenant"), [["all", ["order"]]], "fixture-ok", null, false, "normal");
checkCase("case_0041:2", (mock: any) => process_order_41(mock,"fixture-other-tenant"), [["all", ["order"]]], "fixture-ok", null, false, "normal");
