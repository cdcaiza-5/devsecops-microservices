checkCase("case_0334:1", (mock) => process_library_334(mock,"fixture-report"), [["publish", ["library"]]], "fixture-ok", null, false, "normal");
checkCase("case_0334:2", (mock) => process_library_334(mock,"failed-fixture"), [["publish", ["library"]]], "fixture-ok", null, false, "normal");
