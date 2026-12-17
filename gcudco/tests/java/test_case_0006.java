class Test0006 {
    static void run() throws Exception {
        UnitSupport.check("case_0006:1", mock -> Sample0006.process_portal_6(mock,"fixture-user","training-pass"), new Object[]{new Object[]{"issueSession",new Object[]{"fixture-user"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0006:2", mock -> Sample0006.process_portal_6(mock,"fixture-user","incorrect-fixture"), new Object[]{}, null, null, false, "normal");
    }
}
