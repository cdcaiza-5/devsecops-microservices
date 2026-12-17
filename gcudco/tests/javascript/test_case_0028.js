checkCase("case_0028:1", (mock) => process_image_28(mock,"fixture-payload"), [["storeUpload", ["image", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0028:2", (mock) => process_image_28(mock,"xxxxxxxxxxxx"), [["storeUpload", ["image", "xxxxxxxxxxxx"]]], "fixture-ok", null, false, "normal");
