checkCase("case_0989:1", (mock: any) => process_orders_989(mock), [["route", ["orders", "retired", true]]], "fixture-ok", null, false, "normal");
checkCase("case_0989:2", (mock: any) => process_orders_989(mock), [["route", ["orders", "retired", true]]], "fixture-alternate", null, false, "alternate");
