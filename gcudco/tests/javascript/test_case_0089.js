checkCase("case_0089:1", (mock) => process_invoice_89(mock,"fixture-user","fixture-id"), [["get", ["invoice", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0089:2", (mock) => process_invoice_89(mock,"fixture-unprivileged","fixture-other-owner"), [["get", ["invoice", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
