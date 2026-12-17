checkCase("case_0781:1", (mock: any) => process_image_781(mock,"https://example.invalid/fixture"), [["mockProxy", ["https://example.invalid/fixture"]]], "fixture-ok", null, false, "normal");
checkCase("case_0781:2", (mock: any) => process_image_781(mock,"https://unlisted.invalid/fixture"), [["mockProxy", ["https://unlisted.invalid/fixture"]]], "fixture-ok", null, false, "normal");
