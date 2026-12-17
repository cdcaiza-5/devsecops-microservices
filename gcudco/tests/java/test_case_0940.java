class Test0940 {
    static void run() throws Exception {
        UnitSupport.check("case_0940:1", mock -> Sample0940.process_member_940(mock,"fixture-user","fixture-password"), new Object[]{new Object[]{"issueSession",new Object[]{"fixture-user"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0940:2", mock -> Sample0940.process_member_940(mock,"fixture-user","incorrect-fixture"), new Object[]{new Object[]{"issueSession",new Object[]{"fixture-user"}}}, "fixture-ok", null, false, "normal");
    }
}
