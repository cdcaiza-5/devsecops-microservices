checkCase("case_0551:1", (mock: any) => process_archive_551(mock,"fixture-artifact","fixture-digest"), [["stage", ["archive", "fixture-artifact"]]], "fixture-ok", null, false, "normal");
checkCase("case_0551:2", (mock: any) => process_archive_551(mock,"fixture-artifact","invalid-fixture"), [["stage", ["archive", "fixture-artifact"]]], "fixture-ok", null, false, "normal");
