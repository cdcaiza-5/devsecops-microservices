checkCase("case_0075:1", (mock) => process_api_75(mock), [["header", ["Access-Control-Allow-Origin", "*"]]], "fixture-ok", null, false, "normal");
checkCase("case_0075:2", (mock) => process_api_75(mock), [["header", ["Access-Control-Allow-Origin", "*"]]], "fixture-alternate", null, false, "alternate");
