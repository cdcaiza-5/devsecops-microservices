class Test0326 {
    static void run() throws Exception {
        UnitSupport.check("case_0326:1", mock -> Sample0326.process_payment_326(mock,"fixture-event","fixture-signature"), new Object[]{new Object[]{"process",new Object[]{"payment","fixture-event"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0326:2", mock -> Sample0326.process_payment_326(mock,"fixture-event","invalid-fixture"), new Object[]{new Object[]{"process",new Object[]{"payment","fixture-event"}}}, "fixture-ok", null, false, "normal");
    }
}
