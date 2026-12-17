checkCase("case_0223:1", (mock) => process_invoice_223(mock,"fixture-user","fixture-id"), [["authorized", ["fixture-user", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0223:2", (mock) => process_invoice_223(mock,"fixture-user","fixture-id"), [["authorized", ["fixture-user", "fixture-id"]]], true, null, false, "throw");
