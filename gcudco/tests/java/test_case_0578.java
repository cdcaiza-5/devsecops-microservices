class Test0578 {
    static void run() throws Exception {
        UnitSupport.check("case_0578:1", mock -> Sample0578.process_auth_578(mock,"fixture-user","fixture-password"), new Object[]{new Object[]{"verifyPassword",new Object[]{"fixture-user","fixture-password"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0578:2", mock -> Sample0578.process_auth_578(mock,"fixture-user","fixture-password"), new Object[]{new Object[]{"verifyPassword",new Object[]{"fixture-user","fixture-password"}}}, "fixture-alternate", null, false, "alternate");
    }
}
