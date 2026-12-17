checkCase("case_0944:1", (mock: any) => process_receipt_944(mock,"fixture-user","fixture-id"), [["download", ["receipt", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0944:2", (mock: any) => process_receipt_944(mock,"fixture-unprivileged","fixture-other-owner"), [["download", ["receipt", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
