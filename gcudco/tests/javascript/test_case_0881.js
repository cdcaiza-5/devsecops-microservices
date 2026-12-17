checkCase("case_0881:1", (mock) => process_portal_881(mock,"fixture-payload"), [["response", [200, "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0881:2", (mock) => process_portal_881(mock,"fixture-payload"), [["response", [200, "fixture-payload"]]], "fixture-alternate", null, false, "alternate");
