checkCase("case_0621:1", (mock: any) => process_gateway_621(mock), [["deploy", ["gateway", "unknown"]]], "fixture-ok", null, false, "normal");
checkCase("case_0621:2", (mock: any) => process_gateway_621(mock), [["deploy", ["gateway", "unknown"]]], "fixture-alternate", null, false, "alternate");
