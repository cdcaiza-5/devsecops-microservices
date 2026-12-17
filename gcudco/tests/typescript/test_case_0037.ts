checkCase("case_0037:1", (mock: any) => process_settings_37(mock,"fixture-payload","fixture-signature"), [["apply", ["settings", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0037:2", (mock: any) => process_settings_37(mock,"fixture-payload","invalid-fixture"), [["apply", ["settings", "fixture-payload"]]], "fixture-ok", null, false, "normal");
