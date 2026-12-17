class Test0999 {
    static void run() throws Exception {
        UnitSupport.check("case_0999:1", mock -> Sample0999.process_member_999(mock,"fixture-user","fixture-code","fixture-new"), new Object[]{new Object[]{"changePassword",new Object[]{"fixture-user","fixture-new"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0999:2", mock -> Sample0999.process_member_999(mock,"fixture-user","invalid-fixture","fixture-new"), new Object[]{new Object[]{"changePassword",new Object[]{"fixture-user","fixture-new"}}}, "fixture-ok", null, false, "normal");
    }
}
