class Test0803 {
    static void run() throws Exception {
        UnitSupport.check("case_0803:1", mock -> Sample0803.process_portal_803(mock,"fixture-user","fixture-password"), new Object[]{new Object[]{"verifyPassword",new Object[]{"fixture-user","fixture-password"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0803:2", mock -> Sample0803.process_portal_803(mock,"fixture-user","fixture-password"), new Object[]{new Object[]{"verifyPassword",new Object[]{"fixture-user","fixture-password"}}}, "fixture-alternate", null, false, "alternate");
    }
}
