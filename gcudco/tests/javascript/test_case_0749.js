checkCase("case_0749:1", (mock) => process_settings_749(mock,"fixture-payload"), [["save", ["settings", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0749:2", (mock) => process_settings_749(mock,"fixture-payload"), [["save", ["settings", "fixture-payload"]]], true, null, false, "throw");
