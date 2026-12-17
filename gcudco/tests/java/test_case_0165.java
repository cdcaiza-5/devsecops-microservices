class Test0165 {
    static void run() throws Exception {
        UnitSupport.check("case_0165:1", mock -> Sample0165.process_theme_165(mock,"fixture-payload"), new Object[]{new Object[]{"setConfig",new Object[]{"theme","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0165:2", mock -> Sample0165.process_theme_165(mock,"untrusted-fixture"), new Object[]{new Object[]{"setConfig",new Object[]{"theme","untrusted-fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
