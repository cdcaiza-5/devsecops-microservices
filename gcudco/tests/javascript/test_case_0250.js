checkCase("case_0250:1", (mock) => process_search_250(mock,"fixture-error"), [["response", [500, "fixture-error"]]], "fixture-ok", null, false, "normal");
checkCase("case_0250:2", (mock) => process_search_250(mock,"synthetic-internal-detail"), [["response", [500, "synthetic-internal-detail"]]], "fixture-ok", null, false, "normal");
