checkCase("case_0198:1", (mock) => process_build_198(mock,"fixture-package"), [["approveDependency", ["fixture-package"]]], "fixture-ok", null, false, "normal");
checkCase("case_0198:2", (mock) => process_build_198(mock,"fixture-package"), [["approveDependency", ["fixture-package"]]], "fixture-alternate", null, false, "alternate");
