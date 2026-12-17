class Test0395 {
    static void run() throws Exception {
        UnitSupport.check("case_0395:1", mock -> Sample0395.process_bundle_395(mock,"fixture-artifact"), new Object[]{new Object[]{"acceptArtifact",new Object[]{"bundle","fixture-artifact"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0395:2", mock -> Sample0395.process_bundle_395(mock,"unverified-fixture"), new Object[]{new Object[]{"acceptArtifact",new Object[]{"bundle","unverified-fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
