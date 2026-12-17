checkCase("case_0524:1", (mock: any) => process_leave_524(mock,"fixture-user","fixture-id"), [["approve", ["leave", "fixture-id", "fixture-user"]]], "fixture-ok", null, false, "normal");
checkCase("case_0524:2", (mock: any) => process_leave_524(mock,"fixture-user","fixture-id"), [["approve", ["leave", "fixture-id", "fixture-user"]]], "fixture-alternate", null, false, "alternate");
