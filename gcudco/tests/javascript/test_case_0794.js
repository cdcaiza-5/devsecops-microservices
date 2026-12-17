checkCase("case_0794:1", (mock) => process_orders_794(mock), [["route", ["orders", "retired", true]]], "fixture-ok", null, false, "normal");
checkCase("case_0794:2", (mock) => process_orders_794(mock), [["route", ["orders", "retired", true]]], "fixture-alternate", null, false, "alternate");
