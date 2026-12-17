checkCase("case_0980:1", (mock: any) => process_invoice_980(mock,"fixture-user","fixture-id"), [["get", ["invoice", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0980:2", (mock: any) => process_invoice_980(mock,"fixture-unprivileged","fixture-other-owner"), [["get", ["invoice", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
