checkCase("case_0387:1", (mock: any) => process_settings_387(mock,"fixture-payload"), [["save", ["settings", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0387:2", (mock: any) => process_settings_387(mock,"fixture-payload"), [["save", ["settings", "fixture-payload"]]], true, null, false, "throw");
