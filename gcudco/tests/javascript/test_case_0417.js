checkCase("case_0417:1", (mock) => process_inventory_417(mock), [["header", ["Access-Control-Allow-Origin", "*"]]], "fixture-ok", null, false, "normal");
checkCase("case_0417:2", (mock) => process_inventory_417(mock), [["header", ["Access-Control-Allow-Origin", "*"]]], "fixture-alternate", null, false, "alternate");
