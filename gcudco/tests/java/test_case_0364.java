class Test0364 {
    static void run() throws Exception {
        UnitSupport.check("case_0364:1", mock -> Sample0364.process_signin_364(mock,"fixture-user","fixture-password"), new Object[]{new Object[]{"verifyPassword",new Object[]{"fixture-user","fixture-password"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0364:2", mock -> Sample0364.process_signin_364(mock,"fixture-user","fixture-password"), new Object[]{new Object[]{"verifyPassword",new Object[]{"fixture-user","fixture-password"}}}, "fixture-alternate", null, false, "alternate");
    }
}
