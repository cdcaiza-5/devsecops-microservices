checkCase("case_0508:1", (mock) => process_payment_508(mock,"fixture-event","fixture-signature"), [["process", ["payment", "fixture-event"]]], "fixture-ok", null, false, "normal");
checkCase("case_0508:2", (mock) => process_payment_508(mock,"fixture-event","invalid-fixture"), [["process", ["payment", "fixture-event"]]], "fixture-ok", null, false, "normal");
