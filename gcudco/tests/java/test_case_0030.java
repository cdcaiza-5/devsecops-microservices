class Test0030 {
    static void run() throws Exception {
        UnitSupport.check("case_0030:1", mock -> Sample0030.process_shipment_30(mock,"fixture-event","fixture-signature"), new Object[]{new Object[]{"process",new Object[]{"shipment","fixture-event"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0030:2", mock -> Sample0030.process_shipment_30(mock,"fixture-event","invalid-fixture"), new Object[]{new Object[]{"process",new Object[]{"shipment","fixture-event"}}}, "fixture-ok", null, false, "normal");
    }
}
