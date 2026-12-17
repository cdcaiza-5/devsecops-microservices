class Test0533 {
    static void run() throws Exception {
        UnitSupport.check("case_0533:1", mock -> Sample0533.process_signin_533(mock,"fixture-user","fixture-password"), new Object[]{new Object[]{"verifyPassword",new Object[]{"fixture-user","fixture-password"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0533:2", mock -> Sample0533.process_signin_533(mock,"fixture-user","fixture-password"), new Object[]{new Object[]{"verifyPassword",new Object[]{"fixture-user","fixture-password"}}}, "fixture-alternate", null, false, "alternate");
    }
}
