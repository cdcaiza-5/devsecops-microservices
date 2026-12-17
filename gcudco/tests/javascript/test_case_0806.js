checkCase("case_0806:1", (mock) => process_bundle_806(mock,"fixture-artifact"), [["acceptArtifact", ["bundle", "fixture-artifact"]]], "fixture-ok", null, false, "normal");
checkCase("case_0806:2", (mock) => process_bundle_806(mock,"unverified-fixture"), [["acceptArtifact", ["bundle", "unverified-fixture"]]], "fixture-ok", null, false, "normal");
