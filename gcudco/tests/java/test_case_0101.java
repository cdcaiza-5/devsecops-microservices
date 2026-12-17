class Test0101 {
    static void run() throws Exception {
        UnitSupport.check("case_0101:1", mock -> Sample0101.process_leave_101(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"approve",new Object[]{"leave","fixture-id","fixture-user"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0101:2", mock -> Sample0101.process_leave_101(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"approve",new Object[]{"leave","fixture-id","fixture-user"}}}, "fixture-alternate", null, false, "alternate");
    }
}
