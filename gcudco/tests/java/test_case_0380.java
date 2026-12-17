class Test0380 {
    static void run() throws Exception {
        UnitSupport.check("case_0380:1", mock -> Sample0380.process_logout_380(mock,"fixture-session"), new Object[]{new Object[]{"redirect",new Object[]{"logout"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0380:2", mock -> Sample0380.process_logout_380(mock,"fixture-session"), new Object[]{new Object[]{"redirect",new Object[]{"logout"}}}, "fixture-alternate", null, false, "alternate");
    }
}
