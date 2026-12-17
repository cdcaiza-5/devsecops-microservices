class Test0861 {
    static void run() throws Exception {
        UnitSupport.check("case_0861:1", mock -> Sample0861.process_expense_861(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"approve",new Object[]{"expense","fixture-id","fixture-user"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0861:2", mock -> Sample0861.process_expense_861(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"approve",new Object[]{"expense","fixture-id","fixture-user"}}}, "fixture-alternate", null, false, "alternate");
    }
}
