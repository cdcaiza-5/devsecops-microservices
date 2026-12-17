checkCase("case_0125:1", (mock: any) => process_service_125(mock,"fixture-user","fixture-payload"), [["setConfig", ["service", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0125:2", (mock: any) => process_service_125(mock,"fixture-unprivileged","fixture-payload"), [["setConfig", ["service", "fixture-payload"]]], "fixture-ok", null, false, "normal");
