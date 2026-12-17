checkCase("case_0799:1", (mock: any) => process_policy_799(mock,"fixture-user","fixture-id"), [["remove", ["policy", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0799:2", (mock: any) => process_policy_799(mock,"fixture-user","fixture-id"), [["remove", ["policy", "fixture-id"]]], "fixture-alternate", null, false, "alternate");
