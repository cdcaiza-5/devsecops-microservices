class Test0998 {
    static void run() throws Exception {
        UnitSupport.check("case_0998:1", mock -> Sample0998.process_recovery_998(mock,"fixture-user","fixture-token","fixture-new"), new Object[]{new Object[]{"changePassword",new Object[]{"fixture-user","fixture-new"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0998:2", mock -> Sample0998.process_recovery_998(mock,"fixture-user","invalid-fixture","fixture-new"), new Object[]{new Object[]{"changePassword",new Object[]{"fixture-user","fixture-new"}}}, "fixture-ok", null, false, "normal");
    }
}
