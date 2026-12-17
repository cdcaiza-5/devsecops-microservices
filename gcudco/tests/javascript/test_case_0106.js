checkCase("case_0106:1", (mock) => process_shipment_106(mock,"fixture-id"), [["internalRecord", ["shipment", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0106:2", (mock) => process_shipment_106(mock,"fixture-id"), [["internalRecord", ["shipment", "fixture-id"]]], "fixture-alternate", null, false, "alternate");
