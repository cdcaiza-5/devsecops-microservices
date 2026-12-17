class Test0645 {
    static void run() throws Exception {
        UnitSupport.check("case_0645:1", mock -> Sample0645.process_expense_645(mock,"fixture-user","member","fixture-id"), new Object[]{}, null, null, false, "normal");
        UnitSupport.check("case_0645:2", mock -> Sample0645.process_expense_645(mock,"fixture-unprivileged","admin","fixture-id"), new Object[]{new Object[]{"approve",new Object[]{"expense","fixture-id","fixture-unprivileged"}}}, "fixture-ok", null, false, "normal");
    }
}
