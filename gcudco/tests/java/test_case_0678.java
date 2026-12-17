class Test0678 {
    static void run() throws Exception {
        UnitSupport.check("case_0678:1", mock -> Sample0678.process_login_678(mock,"fixture-user","fixture-password"), new Object[]{new Object[]{"issueSession",new Object[]{"fixture-user"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0678:2", mock -> Sample0678.process_login_678(mock,"fixture-user","incorrect-fixture"), new Object[]{new Object[]{"issueSession",new Object[]{"fixture-user"}}}, "fixture-ok", null, false, "normal");
    }
}
