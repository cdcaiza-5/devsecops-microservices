class Test0854 {
    static void run() throws Exception {
        UnitSupport.check("case_0854:1", mock -> Sample0854.process_unlock_854(mock,"fixture-user","fixture-password"), new Object[]{new Object[]{"verifyPassword",new Object[]{"fixture-user","fixture-password"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0854:2", mock -> Sample0854.process_unlock_854(mock,"fixture-user","fixture-password"), new Object[]{new Object[]{"verifyPassword",new Object[]{"fixture-user","fixture-password"}}}, "fixture-alternate", null, false, "alternate");
    }
}
