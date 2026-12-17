checkCase("case_0343:1", (mock) => process_payroll_demo_343(mock,"fixture-user"), [["exportAll", ["payroll-demo"]]], "fixture-ok", null, false, "normal");
checkCase("case_0343:2", (mock) => process_payroll_demo_343(mock,"fixture-unprivileged"), [["exportAll", ["payroll-demo"]]], "fixture-ok", null, false, "normal");
