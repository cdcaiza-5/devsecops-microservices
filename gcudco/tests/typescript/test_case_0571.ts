checkCase("case_0571:1", (mock: any) => process_medical_demo_571(mock,"fixture-user","fixture-id"), [["get", ["medical-demo", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0571:2", (mock: any) => process_medical_demo_571(mock,"fixture-unprivileged","fixture-other-owner"), [["get", ["medical-demo", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
