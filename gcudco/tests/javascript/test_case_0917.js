checkCase("case_0917:1", (mock) => process_policy_917(mock,"fixture-user","fixture-id"), [["remove", ["policy", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0917:2", (mock) => process_policy_917(mock,"fixture-user","fixture-id"), [["remove", ["policy", "fixture-id"]]], "fixture-alternate", null, false, "alternate");
