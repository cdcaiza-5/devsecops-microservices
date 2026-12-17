checkCase("case_0640:1", (mock) => process_review_640(mock,"fixture-user","fixture-payload"), [["submit", ["review", "fixture-user", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0640:2", (mock) => process_review_640(mock,"fixture-user","fixture-payload"), [["submit", ["review", "fixture-user", "fixture-payload"]]], "fixture-alternate", null, false, "alternate");
