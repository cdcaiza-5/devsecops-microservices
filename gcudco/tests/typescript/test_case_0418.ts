checkCase("case_0418:1", (mock: any) => process_shipment_418(mock,"fixture-id"), [["internalRecord", ["shipment", "fixture-id"]]], "fixture-ok", null, false, "normal");
checkCase("case_0418:2", (mock: any) => process_shipment_418(mock,"fixture-id"), [["internalRecord", ["shipment", "fixture-id"]]], "fixture-alternate", null, false, "alternate");
