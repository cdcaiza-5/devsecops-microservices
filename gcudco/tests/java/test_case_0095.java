class Test0095 {
    static void run() throws Exception {
        UnitSupport.check("case_0095:1", mock -> Sample0095.process_web_95(mock,"fixture-token"), new Object[]{new Object[]{"lookupSession",new Object[]{"fixture-token"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0095:2", mock -> Sample0095.process_web_95(mock,"expired-fixture"), new Object[]{new Object[]{"lookupSession",new Object[]{"expired-fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
