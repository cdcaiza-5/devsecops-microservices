checkCase("case_0476:1", (mock) => process_shipping_476(mock,"fixture-payload"), [["save", ["shipping", "fixture-payload"]]], "fixture-ok", null, false, "normal");
checkCase("case_0476:2", (mock) => process_shipping_476(mock,"invalid-fixture"), [["save", ["shipping", "invalid-fixture"]]], "fixture-ok", null, false, "normal");
