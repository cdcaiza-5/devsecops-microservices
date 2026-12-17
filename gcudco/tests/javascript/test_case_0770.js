checkCase("case_0770:1", (mock) => process_receipt_770(mock,"fixture-user","fixture-id"), [["download", ["receipt", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0770:2", (mock) => process_receipt_770(mock,"fixture-unprivileged","fixture-other-owner"), [["download", ["receipt", "fixture-other-owner"]]], "fixture-ok", null, false, "normal");
