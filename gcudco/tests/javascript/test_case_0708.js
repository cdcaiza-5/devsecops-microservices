checkCase("case_0708:1", (mock) => process_partner_708(mock,"fixture-user",10), [["checkout", ["partner", "fixture-user", 10]]], "fixture-ok", null, false, "normal");
checkCase("case_0708:2", (mock) => process_partner_708(mock,"fixture-user",1), [["checkout", ["partner", "fixture-user", 1]]], "fixture-ok", null, false, "normal");
