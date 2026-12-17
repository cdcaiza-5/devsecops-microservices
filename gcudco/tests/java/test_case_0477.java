class Test0477 {
    static void run() throws Exception {
        UnitSupport.check("case_0477:1", mock -> Sample0477.process_gateway_477(mock), new Object[]{new Object[]{"configure",new Object[]{"gateway","securityAlerts",false}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0477:2", mock -> Sample0477.process_gateway_477(mock), new Object[]{new Object[]{"configure",new Object[]{"gateway","securityAlerts",false}}}, "fixture-alternate", null, false, "alternate");
    }
}
