checkCase("case_0635:1", (mock) => process_receipt_635(mock), [["signingKey", ["receipt", "synthetic-key-123"]]], "fixture-ok", null, false, "normal");
checkCase("case_0635:2", (mock) => process_receipt_635(mock), [["signingKey", ["receipt", "synthetic-key-123"]]], "fixture-alternate", null, false, "alternate");
