checkCase("case_0090:1", (mock) => process_coupon_90(mock,"fixture-user","fixture-code"), [["redeem", ["coupon", "fixture-user", "fixture-code"]]], "fixture-ok", null, false, "normal");
checkCase("case_0090:2", (mock) => process_coupon_90(mock,"fixture-user","fixture-code"), [["redeem", ["coupon", "fixture-user", "fixture-code"]]], "fixture-alternate", null, false, "alternate");
