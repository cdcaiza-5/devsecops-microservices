checkCase("case_0004:1", (mock: any) => process_image_4(mock,"fixture-payload"), [["storeUpload", ["image", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0004:2", (mock: any) => process_image_4(mock,"xxxxxxxxxxxx"), [["storeUpload", ["image", "xxxxxxxxxxxx"]]], "fixture-ok", null, false, "normal");
