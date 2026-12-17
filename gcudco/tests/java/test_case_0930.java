class Test0930 {
    static void run() throws Exception {
        UnitSupport.check("case_0930:1", mock -> Sample0930.process_account_930(mock,"fixture-user","fixture-code","fixture-new"), new Object[]{new Object[]{"changePassword",new Object[]{"fixture-user","fixture-new"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0930:2", mock -> Sample0930.process_account_930(mock,"fixture-user","invalid-fixture","fixture-new"), new Object[]{new Object[]{"changePassword",new Object[]{"fixture-user","fixture-new"}}}, "fixture-ok", null, false, "normal");
    }
}
