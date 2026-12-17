checkCase("case_0931:1", (mock: any) => process_gateway_931(mock), [["header", ["Access-Control-Allow-Origin", "*"]]], "fixture-ok", null, false, "normal");
checkCase("case_0931:2", (mock: any) => process_gateway_931(mock), [["header", ["Access-Control-Allow-Origin", "*"]]], "fixture-alternate", null, false, "alternate");
