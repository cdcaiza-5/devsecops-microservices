checkCase("case_0827:1", (mock: any) => process_release_827(mock,"fixture-package"), [["approveDependency", ["fixture-package"]]], "fixture-ok", null, false, "normal");
checkCase("case_0827:2", (mock: any) => process_release_827(mock,"fixture-package"), [["approveDependency", ["fixture-package"]]], "fixture-alternate", null, false, "alternate");
