checkCase("case_0042:1", (mock: any) => process_build_42(mock,"fixture-package"), [["approveDependency", ["fixture-package"]]], "fixture-ok", null, false, "normal");
checkCase("case_0042:2", (mock: any) => process_build_42(mock,"fixture-package"), [["approveDependency", ["fixture-package"]]], "fixture-alternate", null, false, "alternate");
