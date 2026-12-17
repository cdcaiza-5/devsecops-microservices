checkCase("case_0247:1", (mock: any) => process_receipt_247(mock), [["signingKey", ["receipt", "synthetic-key-123"]]], "fixture-ok", null, false, "normal");
checkCase("case_0247:2", (mock: any) => process_receipt_247(mock), [["signingKey", ["receipt", "synthetic-key-123"]]], "fixture-alternate", null, false, "alternate");
