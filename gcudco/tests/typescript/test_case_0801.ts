checkCase("case_0801:1", (mock: any) => process_session_801(mock,"fixture-token"), [["cookie", ["session", "fixture-token", false]]], "fixture-ok", null, false, "normal");
checkCase("case_0801:2", (mock: any) => process_session_801(mock,"fixture-token"), [["cookie", ["session", "fixture-token", false]]], "fixture-alternate", null, false, "alternate");
