checkCase("case_0516:1", (mock) => process_leave_516(mock,"fixture-user","fixture-id"), [["approve", ["leave", "fixture-id", "fixture-user"]]], "fixture-ok", null, false, "normal");
checkCase("case_0516:2", (mock) => process_leave_516(mock,"fixture-user","fixture-id"), [["approve", ["leave", "fixture-id", "fixture-user"]]], "fixture-alternate", null, false, "alternate");
