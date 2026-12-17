class Test0313 {
    static void run() throws Exception {
        UnitSupport.check("case_0313:1", mock -> Sample0313.process_settings_313(mock,"fixture-payload","fixture-signature"), new Object[]{new Object[]{"apply",new Object[]{"settings","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0313:2", mock -> Sample0313.process_settings_313(mock,"fixture-payload","invalid-fixture"), new Object[]{new Object[]{"apply",new Object[]{"settings","fixture-payload"}}}, "fixture-ok", null, false, "normal");
    }
}
