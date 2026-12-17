checkCase("case_0049:1", (mock: any) => process_document_49(mock,"fixture-user","fixture-id"), [["authorized", ["fixture-user", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0049:2", (mock: any) => process_document_49(mock,"fixture-user","fixture-id"), [["authorized", ["fixture-user", "fixture-id"]]], true, null, false, "throw");
