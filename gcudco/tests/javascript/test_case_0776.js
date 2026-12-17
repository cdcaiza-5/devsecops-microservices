checkCase("case_0776:1", (mock) => process_project_776(mock,"fixture-tenant","fixture-id"), [["get", ["project", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0776:2", (mock) => process_project_776(mock,"fixture-other-tenant","fixture-id"), [["get", ["project", "fixture-id"]]], "fixture-ok", null, false, "normal");
