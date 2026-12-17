checkCase("case_0563:1", (mock: any) => process_bundle_563(mock,"fixture-artifact","fixture-digest"), [["stage", ["bundle", "fixture-artifact"]]], "fixture-ok", null, false, "normal");
checkCase("case_0563:2", (mock: any) => process_bundle_563(mock,"fixture-artifact","invalid-fixture"), [["stage", ["bundle", "fixture-artifact"]]], "fixture-ok", null, false, "normal");
