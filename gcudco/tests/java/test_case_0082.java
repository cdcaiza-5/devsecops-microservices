class Test0082 {
    static void run() throws Exception {
        UnitSupport.check("case_0082:1", mock -> Sample0082.process_mobile_82(mock,"fixture-token"), new Object[]{new Object[]{"lookupSession",new Object[]{"fixture-token"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0082:2", mock -> Sample0082.process_mobile_82(mock,"expired-fixture"), new Object[]{new Object[]{"lookupSession",new Object[]{"expired-fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
