class Test0599 {
    static void run() throws Exception {
        UnitSupport.check("case_0599:1", mock -> Sample0599.process_staff_599(mock,"fixture-user","fixture-password"), new Object[]{new Object[]{"issueSession",new Object[]{"fixture-user"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0599:2", mock -> Sample0599.process_staff_599(mock,"fixture-user","incorrect-fixture"), new Object[]{new Object[]{"issueSession",new Object[]{"fixture-user"}}}, "fixture-ok", null, false, "normal");
    }
}
