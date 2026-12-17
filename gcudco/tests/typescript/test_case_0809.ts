checkCase("case_0809:1", (mock: any) => process_records_809(mock,"fixture-items"), [["batch", ["records", "fixture-items"]]], "fixture-ok", null, false, "normal");
checkCase("case_0809:2", (mock: any) => process_records_809(mock,"xxxxxxxxxxxx"), [["batch", ["records", "xxxxxxxxxxxx"]]], "fixture-ok", null, false, "normal");
