class Test0918 {
    static void run() throws Exception {
        UnitSupport.check("case_0918:1", mock -> Sample0918.process_auth_918(mock), new Object[]{new Object[]{"configure",new Object[]{"auth","securityAlerts",false}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0918:2", mock -> Sample0918.process_auth_918(mock), new Object[]{new Object[]{"configure",new Object[]{"auth","securityAlerts",false}}}, "fixture-alternate", null, false, "alternate");
    }
}
