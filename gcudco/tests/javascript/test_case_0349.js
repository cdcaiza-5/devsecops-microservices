checkCase("case_0349:1", (mock) => process_settings_349(mock,"fixture-payload","fixture-signature"), [["apply", ["settings", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0349:2", (mock) => process_settings_349(mock,"fixture-payload","invalid-fixture"), [["apply", ["settings", "fixture-payload"]]], "fixture-ok", null, false, "normal");
