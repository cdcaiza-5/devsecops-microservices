checkCase("case_0817:1", (mock: any) => process_voucher_817(mock,"fixture-user","fixture-code"), [["redeem", ["voucher", "fixture-user", "fixture-code"]]], "fixture-ok", null, false, "normal");
checkCase("case_0817:2", (mock: any) => process_voucher_817(mock,"fixture-user","fixture-code"), [["redeem", ["voucher", "fixture-user", "fixture-code"]]], "fixture-alternate", null, false, "alternate");
