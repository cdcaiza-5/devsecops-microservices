checkCase("case_0269:1", (mock) => process_release_269(mock,"fixture-package"), [["approveDependency", ["fixture-package"]]], "fixture-ok", null, false, "normal");
checkCase("case_0269:2", (mock) => process_release_269(mock,"fixture-package"), [["approveDependency", ["fixture-package"]]], "fixture-alternate", null, false, "alternate");
