checkCase("case_0149:1", (mock) => process_service_149(mock,"fixture-user","fixture-payload"), [["setConfig", ["service", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0149:2", (mock) => process_service_149(mock,"fixture-unprivileged","fixture-payload"), [["setConfig", ["service", "fixture-payload"]]], "fixture-ok", null, false, "normal");
