checkCase("case_0392:1", (mock) => process_bundle_392(mock,"fixture-artifact","fixture-digest"), [["stage", ["bundle", "fixture-artifact"]]], "fixture-ok", null, false, "normal");
checkCase("case_0392:2", (mock) => process_bundle_392(mock,"fixture-artifact","invalid-fixture"), [["stage", ["bundle", "fixture-artifact"]]], "fixture-ok", null, false, "normal");
