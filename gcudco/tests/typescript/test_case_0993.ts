checkCase("case_0993:1", (mock: any) => process_shipment_993(mock,"fixture-event","fixture-signature"), [["process", ["shipment", "fixture-event"]]], "fixture-ok", null, false, "normal");
checkCase("case_0993:2", (mock: any) => process_shipment_993(mock,"fixture-event","invalid-fixture"), [["process", ["shipment", "fixture-event"]]], "fixture-ok", null, false, "normal");
