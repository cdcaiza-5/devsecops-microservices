class Test0608 {
    static void run() throws Exception {
        UnitSupport.check("case_0608:1", mock -> Sample0608.process_bundle_608(mock,"fixture-artifact","fixture-digest"), new Object[]{new Object[]{"stage",new Object[]{"bundle","fixture-artifact"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0608:2", mock -> Sample0608.process_bundle_608(mock,"fixture-artifact","invalid-fixture"), new Object[]{new Object[]{"stage",new Object[]{"bundle","fixture-artifact"}}}, "fixture-ok", null, false, "normal");
    }
}
