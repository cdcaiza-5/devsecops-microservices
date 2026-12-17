class Test0410 {
    static void run() throws Exception {
        UnitSupport.check("case_0410:1", mock -> Sample0410.process_debug_410(mock), new Object[]{new Object[]{"route",new Object[]{"debug","test",true}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0410:2", mock -> Sample0410.process_debug_410(mock), new Object[]{new Object[]{"route",new Object[]{"debug","test",true}}}, "fixture-alternate", null, false, "alternate");
    }
}
