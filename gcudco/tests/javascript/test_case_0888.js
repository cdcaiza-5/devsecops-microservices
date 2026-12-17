checkCase("case_0888:1", (mock) => process_catalog_888(mock,"fixture-query"), [["search", ["catalog", "fixture-query"]]], "fixture-ok", null, false, "normal");
checkCase("case_0888:2", (mock) => process_catalog_888(mock,"fixture-query"), [["search", ["catalog", "fixture-query"]]], "fixture-alternate", null, false, "alternate");
