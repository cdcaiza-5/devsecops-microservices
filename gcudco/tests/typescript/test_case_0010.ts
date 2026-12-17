checkCase("case_0010:1", (mock: any) => process_inventory_10(mock), [["header", ["Access-Control-Allow-Origin", "*"]]], "fixture-ok", null, false, "normal");
checkCase("case_0010:2", (mock: any) => process_inventory_10(mock), [["header", ["Access-Control-Allow-Origin", "*"]]], "fixture-alternate", null, false, "alternate");
