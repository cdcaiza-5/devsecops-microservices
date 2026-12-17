checkCase("case_0308:1", (mock: any) => process_project_308(mock,"fixture-tenant","fixture-id"), [["get", ["project", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0308:2", (mock: any) => process_project_308(mock,"fixture-other-tenant","fixture-id"), [["get", ["project", "fixture-id"]]], "fixture-ok", null, false, "normal");
