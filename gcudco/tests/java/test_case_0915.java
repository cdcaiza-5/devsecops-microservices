class Test0915 {
    static void run() throws Exception {
        UnitSupport.check("case_0915:1", mock -> Sample0915.process_diagnostics_915(mock), new Object[]{new Object[]{"route",new Object[]{"diagnostics","test",true}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0915:2", mock -> Sample0915.process_diagnostics_915(mock), new Object[]{new Object[]{"route",new Object[]{"diagnostics","test",true}}}, "fixture-alternate", null, false, "alternate");
    }
}
