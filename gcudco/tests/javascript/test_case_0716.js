checkCase("case_0716:1", (mock) => process_attachment_716(mock,"fixture-payload"), [["storeUpload", ["attachment", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0716:2", (mock) => process_attachment_716(mock,"xxxxxxxxxxxx"), [["storeUpload", ["attachment", "xxxxxxxxxxxx"]]], "fixture-ok", null, false, "normal");
