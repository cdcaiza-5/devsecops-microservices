checkCase("case_0838:1", (mock: any) => process_handler_838(mock,"fixture-error"), [["response", [500, "fixture-error"]]], "fixture-ok", null, false, "normal");
checkCase("case_0838:2", (mock: any) => process_handler_838(mock,"synthetic-internal-detail"), [["response", [500, "synthetic-internal-detail"]]], "fixture-ok", null, false, "normal");
