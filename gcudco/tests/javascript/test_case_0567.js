checkCase("case_0567:1", (mock) => process_checkout_567(mock,"fixture-error"), [["response", [500, "fixture-error"]]], "fixture-ok", null, false, "normal");
checkCase("case_0567:2", (mock) => process_checkout_567(mock,"synthetic-internal-detail"), [["response", [500, "synthetic-internal-detail"]]], "fixture-ok", null, false, "normal");
