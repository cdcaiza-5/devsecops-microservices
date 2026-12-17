checkCase("case_0925:1", (mock: any) => process_customer_925(mock,"fixture-user","fixture-id"), [["getFull", ["customer", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0925:2", (mock: any) => process_customer_925(mock,"fixture-unprivileged","fixture-other-owner"), [["getFull", ["customer", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
