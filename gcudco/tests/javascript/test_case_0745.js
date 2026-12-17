checkCase("case_0745:1", (mock) => process_worker_745(mock,"https://example.invalid/fixture"), [["register", ["worker", "https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0745:2", (mock) => process_worker_745(mock,"https://unlisted.invalid/fixture"), [["register", ["worker", "https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
