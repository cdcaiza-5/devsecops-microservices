checkCase("case_0669:1", (mock) => process_shipment_669(mock,"fixture-event","fixture-signature"), [["process", ["shipment", "fixture-event"]]], "fixture-ok", null, false, "normal");
checkCase("case_0669:2", (mock) => process_shipment_669(mock,"fixture-event","invalid-fixture"), [["process", ["shipment", "fixture-event"]]], "fixture-ok", null, false, "normal");
