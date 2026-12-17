checkCase("case_0153:1", (mock: any) => process_token_153(mock), [["signingKey", ["token", "synthetic-key-123"]]], "fixture-ok", null, false, "normal");
checkCase("case_0153:2", (mock: any) => process_token_153(mock), [["signingKey", ["token", "synthetic-key-123"]]], "fixture-alternate", null, false, "alternate");
