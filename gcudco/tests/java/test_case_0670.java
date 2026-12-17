class Test0670 {
    static void run() throws Exception {
        UnitSupport.check("case_0670:1", mock -> Sample0670.process_session_670(mock,"fixture-user","fixture-password"), new Object[]{new Object[]{"issueSession",new Object[]{"fixture-user"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0670:2", mock -> Sample0670.process_session_670(mock,"fixture-user","incorrect-fixture"), new Object[]{new Object[]{"issueSession",new Object[]{"fixture-user"}}}, "fixture-ok", null, false, "normal");
    }
}
