class Test0481 {
    static void run() throws Exception {
        UnitSupport.check("case_0481:1", mock -> Sample0481.process_transactions_481(mock,"fixture-user"), new Object[]{new Object[]{"exportAll",new Object[]{"transactions"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0481:2", mock -> Sample0481.process_transactions_481(mock,"fixture-user"), new Object[]{new Object[]{"exportAll",new Object[]{"transactions"}}}, "fixture-alternate", null, false, "alternate");
    }
}
