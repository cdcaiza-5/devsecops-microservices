checkCase("case_0274:1", (mock) => process_policy_274(mock,"fixture-payload"), [["setConfig", ["policy", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0274:2", (mock) => process_policy_274(mock,"untrusted-fixture"), [["setConfig", ["policy", "untrusted-fixture"]]], "fixture-ok", null, false, "normal");
