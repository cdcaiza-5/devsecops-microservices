class Test0454 {
    static void run() throws Exception {
        UnitSupport.check("case_0454:1", mock -> Sample0454.process_console_454(mock), new Object[]{new Object[]{"configure",new Object[]{"console","password","training-default"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0454:2", mock -> Sample0454.process_console_454(mock), new Object[]{new Object[]{"configure",new Object[]{"console","password","training-default"}}}, "fixture-alternate", null, false, "alternate");
    }
}
