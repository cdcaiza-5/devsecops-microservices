checkCase("case_0526:1", (mock: any) => process_shipping_526(mock,"fixture-payload"), [["save", ["shipping", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0526:2", (mock: any) => process_shipping_526(mock,"invalid-fixture"), [["save", ["shipping", "invalid-fixture"]]], "fixture-ok", null, false, "normal");
