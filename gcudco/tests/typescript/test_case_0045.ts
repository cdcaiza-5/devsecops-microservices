checkCase("case_0045:1", (mock: any) => process_policy_45(mock,"fixture-payload"), [["setConfig", ["policy", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0045:2", (mock: any) => process_policy_45(mock,"untrusted-fixture"), [["setConfig", ["policy", "untrusted-fixture"]]], "fixture-ok", null, false, "normal");
