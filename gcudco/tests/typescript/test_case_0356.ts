checkCase("case_0356:1", (mock: any) => process_attachment_356(mock,"fixture-payload"), [["storeUpload", ["attachment", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0356:2", (mock: any) => process_attachment_356(mock,"xxxxxxxxxxxx"), [["storeUpload", ["attachment", "xxxxxxxxxxxx"]]], "fixture-ok", null, false, "normal");
