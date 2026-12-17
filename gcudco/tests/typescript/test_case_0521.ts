checkCase("case_0521:1", (mock: any) => process_search_521(mock,"fixture-error"), [["response", [500, "fixture-error"]]], "fixture-ok", null, false, "normal");
checkCase("case_0521:2", (mock: any) => process_search_521(mock,"synthetic-internal-detail"), [["response", [500, "synthetic-internal-detail"]]], "fixture-ok", null, false, "normal");
