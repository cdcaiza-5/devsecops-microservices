checkCase("case_0912:1", (mock) => process_notification_912(mock,"https://example.invalid/fixture"), [["mockCallback", ["https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0912:2", (mock) => process_notification_912(mock,"https://unlisted.invalid/fixture"), [["mockCallback", ["https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
