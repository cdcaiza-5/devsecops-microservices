checkCase("case_0451:1", (mock: any) => process_gateway_451(mock,"fixture-user","fixture-payload"), [["setConfig", ["gateway", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0451:2", (mock: any) => process_gateway_451(mock,"fixture-unprivileged","fixture-payload"), [["setConfig", ["gateway", "fixture-payload"]]], "fixture-ok", null, false, "normal");
