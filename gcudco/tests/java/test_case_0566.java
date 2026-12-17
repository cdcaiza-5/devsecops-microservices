class Test0566 {
    static void run() throws Exception {
        UnitSupport.check("case_0566:1", mock -> Sample0566.process_account_566(mock,"fixture-id"), new Object[]{new Object[]{"internalRecord",new Object[]{"account","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0566:2", mock -> Sample0566.process_account_566(mock,"fixture-id"), new Object[]{new Object[]{"internalRecord",new Object[]{"account","fixture-id"}}}, "fixture-alternate", null, false, "alternate");
    }
}
