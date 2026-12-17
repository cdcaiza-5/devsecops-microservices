checkCase("case_0079:1", (mock: any) => process_api_79(mock), [["header", ["Access-Control-Allow-Origin", "*"]]], "fixture-ok", null, false, "normal");
checkCase("case_0079:2", (mock: any) => process_api_79(mock), [["header", ["Access-Control-Allow-Origin", "*"]]], "fixture-alternate", null, false, "alternate");
