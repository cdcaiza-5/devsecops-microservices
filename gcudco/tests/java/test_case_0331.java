class Test0331 {
    static void run() throws Exception {
        UnitSupport.check("case_0331:1", mock -> Sample0331.process_shipment_331(mock,"fixture-id"), new Object[]{new Object[]{"internalRecord",new Object[]{"shipment","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0331:2", mock -> Sample0331.process_shipment_331(mock,"fixture-id"), new Object[]{new Object[]{"internalRecord",new Object[]{"shipment","fixture-id"}}}, "fixture-alternate", null, false, "alternate");
    }
}
