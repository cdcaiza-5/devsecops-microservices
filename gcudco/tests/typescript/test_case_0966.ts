checkCase("case_0966:1", (mock: any) => process_invoice_966(mock,"fixture-user","fixture-id"), [["get", ["invoice", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0966:2", (mock: any) => process_invoice_966(mock,"fixture-unprivileged","fixture-other-owner"), [["get", ["invoice", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
