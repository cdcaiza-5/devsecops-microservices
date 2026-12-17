checkCase("case_0342:1", (mock) => process_order_342(mock,"fixture-tenant"), [["all", ["order"]]], "fixture-ok", null, false, "normal");
checkCase("case_0342:2", (mock) => process_order_342(mock,"fixture-other-tenant"), [["all", ["order"]]], "fixture-ok", null, false, "normal");
