class Test0378 {
    static void run() throws Exception {
        UnitSupport.check("case_0378:1", mock -> Sample0378.process_orders_378(mock), new Object[]{new Object[]{"route",new Object[]{"orders","retired",true}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0378:2", mock -> Sample0378.process_orders_378(mock), new Object[]{new Object[]{"route",new Object[]{"orders","retired",true}}}, "fixture-alternate", null, false, "alternate");
    }
}
