class Test0450 {
    static void run() throws Exception {
        UnitSupport.check("case_0450:1", mock -> Sample0450.process_update_450(mock,"fixture-payload","fixture-signature"), new Object[]{new Object[]{"apply",new Object[]{"update","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0450:2", mock -> Sample0450.process_update_450(mock,"fixture-payload","invalid-fixture"), new Object[]{new Object[]{"apply",new Object[]{"update","fixture-payload"}}}, "fixture-ok", null, false, "normal");
    }
}
