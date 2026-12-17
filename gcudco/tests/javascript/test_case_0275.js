checkCase("case_0275:1", (mock) => process_gateway_275(mock), [["configure", ["gateway", "securityAlerts", false]]], "fixture-ok", null, false, "normal");
checkCase("case_0275:2", (mock) => process_gateway_275(mock), [["configure", ["gateway", "securityAlerts", false]]], "fixture-alternate", null, false, "alternate");
