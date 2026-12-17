checkCase("case_0853:1", (mock: any) => process_marketplace_853(mock,"fixture-user",10), [["checkout", ["marketplace", "fixture-user", 10]]], "fixture-ok", null, false, "normal");
checkCase("case_0853:2", (mock: any) => process_marketplace_853(mock,"fixture-user",1), [["checkout", ["marketplace", "fixture-user", 1]]], "fixture-ok", null, false, "normal");
