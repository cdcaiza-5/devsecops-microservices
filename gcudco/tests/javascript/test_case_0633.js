checkCase("case_0633:1", (mock) => process_api_633(mock,"fixture-payload"), [["response", [200, "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0633:2", (mock) => process_api_633(mock,"fixture-payload"), [["response", [200, "fixture-payload"]]], "fixture-alternate", null, false, "alternate");
