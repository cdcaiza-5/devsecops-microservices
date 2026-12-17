checkCase("case_0237:1", (mock) => process_voucher_237(mock,"fixture-user","fixture-code"), [["redeem", ["voucher", "fixture-user", "fixture-code"]]], "fixture-ok", null, false, "normal");
checkCase("case_0237:2", (mock) => process_voucher_237(mock,"fixture-user","fixture-code"), [["redeem", ["voucher", "fixture-user", "fixture-code"]]], "fixture-alternate", null, false, "alternate");
