checkCase("case_0489:1", (mock: any) => process_payment_489(mock,"fixture-event","fixture-signature"), [["process", ["payment", "fixture-event"]]], "fixture-ok", null, false, "normal");
checkCase("case_0489:2", (mock: any) => process_payment_489(mock,"fixture-event","invalid-fixture"), [["process", ["payment", "fixture-event"]]], "fixture-ok", null, false, "normal");
