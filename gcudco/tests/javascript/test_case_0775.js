checkCase("case_0775:1", (mock) => process_customer_775(mock,"fixture-user","fixture-id"), [["getFull", ["customer", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0775:2", (mock) => process_customer_775(mock,"fixture-unprivileged","fixture-other-owner"), [["getFull", ["customer", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
