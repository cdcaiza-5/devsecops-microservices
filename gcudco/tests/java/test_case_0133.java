class Test0133 {
    static void run() throws Exception {
        UnitSupport.check("case_0133:1", mock -> Sample0133.process_federation_133(mock,"fixture-user","fixture-payload"), new Object[]{new Object[]{"issueSession",new Object[]{"fixture-user"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0133:2", mock -> Sample0133.process_federation_133(mock,"fixture-user","unverified-fixture"), new Object[]{new Object[]{"issueSession",new Object[]{"fixture-user"}}}, "fixture-ok", null, false, "normal");
    }
}
