checkCase("case_0658:1", (mock: any) => process_api_key_658(mock,"fixture-secret"), [["save", ["api-key", "fixture-secret"]]], "fixture-ok", null, false, "normal");
checkCase("case_0658:2", (mock: any) => process_api_key_658(mock,"synthetic-private"), [["save", ["api-key", "synthetic-private"]]], "fixture-ok", null, false, "normal");
