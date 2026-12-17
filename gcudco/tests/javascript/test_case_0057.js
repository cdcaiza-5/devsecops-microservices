checkCase("case_0057:1", (mock) => process_document_57(mock,"fixture-user","fixture-id"), [["get", ["document", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0057:2", (mock) => process_document_57(mock,"fixture-unprivileged","fixture-other-owner"), [["get", ["document", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
