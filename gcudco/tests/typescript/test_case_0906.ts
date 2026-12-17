checkCase("case_0906:1", (mock: any) => process_record_906(mock,"fixture-user","fixture-id"), [["remove", ["record", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0906:2", (mock: any) => process_record_906(mock,"fixture-user","fixture-id"), [["remove", ["record", "fixture-id"]]], "fixture-alternate", null, false, "alternate");
