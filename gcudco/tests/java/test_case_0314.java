class Test0314 {
    static void run() throws Exception {
        UnitSupport.check("case_0314:1", mock -> Sample0314.process_session_314(mock,"fixture-token"), new Object[]{new Object[]{"cookie",new Object[]{"session","fixture-token",false}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0314:2", mock -> Sample0314.process_session_314(mock,"fixture-token"), new Object[]{new Object[]{"cookie",new Object[]{"session","fixture-token",false}}}, "fixture-alternate", null, false, "alternate");
    }
}
