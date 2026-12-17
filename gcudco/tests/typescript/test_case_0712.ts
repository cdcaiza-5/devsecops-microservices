checkCase("case_0712:1", (mock: any) => process_partner_712(mock,"fixture-user",10), [["checkout", ["partner", "fixture-user", 10]]], "fixture-ok", null, false, "normal");
checkCase("case_0712:2", (mock: any) => process_partner_712(mock,"fixture-user",1), [["checkout", ["partner", "fixture-user", 1]]], "fixture-ok", null, false, "normal");
