checkCase("case_0811:1", (mock) => process_archive_811(mock,"fixture-artifact","fixture-digest"), [["stage", ["archive", "fixture-artifact"]]], "fixture-ok", null, false, "normal");
checkCase("case_0811:2", (mock) => process_archive_811(mock,"fixture-artifact","invalid-fixture"), [["stage", ["archive", "fixture-artifact"]]], "fixture-ok", null, false, "normal");
