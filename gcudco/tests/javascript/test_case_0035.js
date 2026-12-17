checkCase("case_0035:1", (mock) => process_gateway_35(mock,"fixture-user","fixture-payload"), [["setConfig", ["gateway", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0035:2", (mock) => process_gateway_35(mock,"fixture-unprivileged","fixture-payload"), [["setConfig", ["gateway", "fixture-payload"]]], "fixture-ok", null, false, "normal");
