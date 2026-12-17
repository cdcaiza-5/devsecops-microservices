checkCase("case_0362:1", (mock) => process_refund_362(mock,"fixture-id"), [["complete", ["refund", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0362:2", (mock) => process_refund_362(mock,"fixture-id"), [["complete", ["refund", "fixture-id"]]], "fixture-alternate", null, false, "alternate");
