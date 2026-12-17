checkCase("case_0135:1", (mock: any) => process_workspace_135(mock,"fixture-tenant","fixture-id"), [["get", ["workspace", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0135:2", (mock: any) => process_workspace_135(mock,"fixture-other-tenant","fixture-id"), [["get", ["workspace", "fixture-id"]]], "fixture-ok", null, false, "normal");
