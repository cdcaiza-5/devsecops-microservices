checkCase("case_0212:1", (mock) => process_wallet_212(mock,"fixture-user",5), [["credit", ["wallet", "fixture-user", 5]]], "fixture-ok", null, false, "normal");
checkCase("case_0212:2", (mock) => process_wallet_212(mock,"fixture-user",-1), [["credit", ["wallet", "fixture-user", -1]]], "fixture-ok", null, false, "normal");
