checkCase("case_0991:1", (mock: any) => process_coupon_991(mock,"fixture-user","fixture-code"), [["redeem", ["coupon", "fixture-user", "fixture-code"]]], "fixture-ok", null, false, "normal");
checkCase("case_0991:2", (mock: any) => process_coupon_991(mock,"fixture-user","fixture-code"), [["redeem", ["coupon", "fixture-user", "fixture-code"]]], "fixture-alternate", null, false, "alternate");
