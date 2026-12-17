checkCase("case_0063:1", (mock) => process_workspace_63(mock,"fixture-tenant","fixture-id"), [["get", ["workspace", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0063:2", (mock) => process_workspace_63(mock,"fixture-other-tenant","fixture-id"), [["get", ["workspace", "fixture-id"]]], "fixture-ok", null, false, "normal");
