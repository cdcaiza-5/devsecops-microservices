checkCase("case_0879:1", (mock: any) => process_invoice_879(mock,"fixture-user","fixture-id"), [["authorized", ["fixture-user", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0879:2", (mock: any) => process_invoice_879(mock,"fixture-user","fixture-id"), [["authorized", ["fixture-user", "fixture-id"]]], true, null, false, "throw");
