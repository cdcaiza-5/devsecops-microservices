class Test0354 {
    static void run() throws Exception {
        UnitSupport.check("case_0354:1", mock -> Sample0354.process_marketplace_354(mock,"fixture-user",10), new Object[]{new Object[]{"checkout",new Object[]{"marketplace","fixture-user",10}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0354:2", mock -> Sample0354.process_marketplace_354(mock,"fixture-user",1), new Object[]{new Object[]{"checkout",new Object[]{"marketplace","fixture-user",1}}}, "fixture-ok", null, false, "normal");
    }
}
