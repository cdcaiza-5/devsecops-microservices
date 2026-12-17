checkCase("case_0176:1", (mock) => process_image_176(mock,"https://example.invalid/fixture"), [["mockProxy", ["https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0176:2", (mock) => process_image_176(mock,"https://unlisted.invalid/fixture"), [["mockProxy", ["https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
