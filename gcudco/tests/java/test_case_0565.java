class Test0565 {
    static void run() throws Exception {
        UnitSupport.check("case_0565:1", mock -> Sample0565.process_account_565(mock,"fixture-payload"), new Object[]{new Object[]{"cache",new Object[]{"account","fixture-payload","public"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0565:2", mock -> Sample0565.process_account_565(mock,"fixture-payload"), new Object[]{new Object[]{"cache",new Object[]{"account","fixture-payload","public"}}}, "fixture-alternate", null, false, "alternate");
    }
}
