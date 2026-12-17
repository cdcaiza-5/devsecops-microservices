checkCase("case_0994:1", (mock: any) => process_wallet_994(mock,"fixture-user",5), [["credit", ["wallet", "fixture-user", 5]]], "fixture-ok", null, false, "normal");
checkCase("case_0994:2", (mock: any) => process_wallet_994(mock,"fixture-user",-1), [["credit", ["wallet", "fixture-user", -1]]], "fixture-ok", null, false, "normal");
