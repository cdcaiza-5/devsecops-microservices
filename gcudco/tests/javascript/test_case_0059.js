checkCase("case_0059:1", (mock) => process_plugin_59(mock,"fixture-artifact"), [["acceptArtifact", ["plugin", "fixture-artifact"]]], "fixture-ok", null, false, "normal");
checkCase("case_0059:2", (mock) => process_plugin_59(mock,"unverified-fixture"), [["acceptArtifact", ["plugin", "unverified-fixture"]]], "fixture-ok", null, false, "normal");
