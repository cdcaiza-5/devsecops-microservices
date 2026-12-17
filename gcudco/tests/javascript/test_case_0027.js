checkCase("case_0027:1", (mock) => process_adapter_27(mock,"https://example.invalid/fixture"), [["register", ["adapter", "https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0027:2", (mock) => process_adapter_27(mock,"https://unlisted.invalid/fixture"), [["register", ["adapter", "https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
