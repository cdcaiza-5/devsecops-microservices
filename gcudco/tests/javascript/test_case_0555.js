checkCase("case_0555:1", (mock) => process_invoice_555(mock,"fixture-user","fixture-id"), [["get", ["invoice", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0555:2", (mock) => process_invoice_555(mock,"fixture-unprivileged","fixture-other-owner"), [["get", ["invoice", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
