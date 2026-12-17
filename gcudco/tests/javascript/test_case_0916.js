checkCase("case_0916:1", (mock) => process_medical_demo_916(mock,"fixture-user","fixture-id"), [["get", ["medical-demo", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0916:2", (mock) => process_medical_demo_916(mock,"fixture-unprivileged","fixture-other-owner"), [["get", ["medical-demo", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
