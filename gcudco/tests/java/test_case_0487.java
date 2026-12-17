class Test0487 {
    static void run() throws Exception {
        UnitSupport.check("case_0487:1", mock -> Sample0487.process_reset_487(mock,"fixture-user","fixture-token","fixture-new"), new Object[]{new Object[]{"changePassword",new Object[]{"fixture-user","fixture-new"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0487:2", mock -> Sample0487.process_reset_487(mock,"fixture-user","invalid-fixture","fixture-new"), new Object[]{new Object[]{"changePassword",new Object[]{"fixture-user","fixture-new"}}}, "fixture-ok", null, false, "normal");
    }
}
