class Test0156 {
    static void run() throws Exception {
        UnitSupport.check("case_0156:1", mock -> Sample0156.process_expense_156(mock,"fixture-user","fixture-id",true), new Object[]{new Object[]{"setField",new Object[]{"expense","fixture-id","approved",true}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0156:2", mock -> Sample0156.process_expense_156(mock,"fixture-user","fixture-id",true), new Object[]{new Object[]{"setField",new Object[]{"expense","fixture-id","approved",true}}}, "fixture-ok", null, false, "normal");
    }
}
