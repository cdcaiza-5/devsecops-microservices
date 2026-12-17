checkCase("case_0790:1", (mock) => process_credential_790(mock,"fixture-secret"), [["save", ["credential", "fixture-secret"]]], "fixture-ok", null, false, "normal");
checkCase("case_0790:2", (mock) => process_credential_790(mock,"synthetic-private"), [["save", ["credential", "synthetic-private"]]], "fixture-ok", null, false, "normal");
