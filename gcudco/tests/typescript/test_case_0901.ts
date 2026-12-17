checkCase("case_0901:1", (mock: any) => process_payroll_demo_901(mock,"fixture-user"), [["exportAll", ["payroll-demo"]]], "fixture-ok", null, false, "normal");
checkCase("case_0901:2", (mock: any) => process_payroll_demo_901(mock,"fixture-unprivileged"), [["exportAll", ["payroll-demo"]]], "fixture-ok", null, false, "normal");
