checkCase("case_0452:1", (mock) => process_token_452(mock), [["signingKey", ["token", "synthetic-key-123"]]], "fixture-ok", null, false, "normal");
checkCase("case_0452:2", (mock) => process_token_452(mock), [["signingKey", ["token", "synthetic-key-123"]]], "fixture-alternate", null, false, "alternate");
