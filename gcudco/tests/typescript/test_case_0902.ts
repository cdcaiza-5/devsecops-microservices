checkCase("case_0902:1", (mock: any) => process_refund_902(mock,"fixture-id"), [["complete", ["refund", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0902:2", (mock: any) => process_refund_902(mock,"fixture-id"), [["complete", ["refund", "fixture-id"]]], "fixture-alternate", null, false, "alternate");
