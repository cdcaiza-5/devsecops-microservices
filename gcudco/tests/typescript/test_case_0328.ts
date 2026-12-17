checkCase("case_0328:1", (mock: any) => process_auth_328(mock), [["configure", ["auth", "securityAlerts", false]]], "fixture-ok", null, false, "normal");
checkCase("case_0328:2", (mock: any) => process_auth_328(mock), [["configure", ["auth", "securityAlerts", false]]], "fixture-alternate", null, false, "alternate");
