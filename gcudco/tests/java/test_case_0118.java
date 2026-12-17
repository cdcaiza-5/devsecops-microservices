class Test0118 {
    static void run() throws Exception {
        UnitSupport.check("case_0118:1", mock -> Sample0118.process_plugin_118(mock,"fixture-artifact"), new Object[]{new Object[]{"acceptArtifact",new Object[]{"plugin","fixture-artifact"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0118:2", mock -> Sample0118.process_plugin_118(mock,"unverified-fixture"), new Object[]{new Object[]{"acceptArtifact",new Object[]{"plugin","unverified-fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
