checkCase("case_0150:1", (mock: any) => process_api_150(mock,"fixture-payload"), [["response", [200, "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0150:2", (mock: any) => process_api_150(mock,"fixture-payload"), [["response", [200, "fixture-payload"]]], "fixture-alternate", null, false, "alternate");
