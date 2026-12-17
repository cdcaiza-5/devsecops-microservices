checkCase("case_0884:1", (mock) => process_route_884(mock,"fixture-error"), [["response", [500, "fixture-error"]]], "fixture-ok", null, false, "normal");
checkCase("case_0884:2", (mock) => process_route_884(mock,"synthetic-internal-detail"), [["response", [500, "synthetic-internal-detail"]]], "fixture-ok", null, false, "normal");
