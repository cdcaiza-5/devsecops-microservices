checkCase("case_0587:1", (mock) => process_session_587(mock,"fixture-token"), [["cookie", ["session", "fixture-token", false]]], "fixture-ok", null, false, "normal");
checkCase("case_0587:2", (mock) => process_session_587(mock,"fixture-token"), [["cookie", ["session", "fixture-token", false]]], "fixture-alternate", null, false, "alternate");
