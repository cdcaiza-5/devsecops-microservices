checkCase("case_0872:1", (mock) => process_api_key_872(mock,"fixture-secret"), [["save", ["api-key", "fixture-secret"]]], "fixture-ok", null, false, "normal");
checkCase("case_0872:2", (mock) => process_api_key_872(mock,"synthetic-private"), [["save", ["api-key", "synthetic-private"]]], "fixture-ok", null, false, "normal");
