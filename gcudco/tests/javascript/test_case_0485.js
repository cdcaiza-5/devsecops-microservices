checkCase("case_0485:1", (mock) => process_gateway_485(mock), [["header", ["Access-Control-Allow-Origin", "*"]]], "fixture-ok", null, false, "normal");
checkCase("case_0485:2", (mock) => process_gateway_485(mock), [["header", ["Access-Control-Allow-Origin", "*"]]], "fixture-alternate", null, false, "alternate");
