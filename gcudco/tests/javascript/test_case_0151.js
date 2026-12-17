checkCase("case_0151:1", (mock) => process_document_151(mock,"fixture-user","fixture-id"), [["authorized", ["fixture-user", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0151:2", (mock) => process_document_151(mock,"fixture-user","fixture-id"), [["authorized", ["fixture-user", "fixture-id"]]], true, null, false, "throw");
