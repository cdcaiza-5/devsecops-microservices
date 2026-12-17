checkCase("case_0074:1", (mock: any) => process_document_74(mock,"fixture-user","fixture-id"), [["get", ["document", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0074:2", (mock: any) => process_document_74(mock,"fixture-unprivileged","fixture-other-owner"), [["get", ["document", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
