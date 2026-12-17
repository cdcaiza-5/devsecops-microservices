class Test0309 {
    static void run() throws Exception {
        UnitSupport.check("case_0309:1", mock -> Sample0309.process_archive_309(mock,"fixture-artifact","fixture-digest"), new Object[]{new Object[]{"stage",new Object[]{"archive","fixture-artifact"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0309:2", mock -> Sample0309.process_archive_309(mock,"fixture-artifact","invalid-fixture"), new Object[]{new Object[]{"stage",new Object[]{"archive","fixture-artifact"}}}, "fixture-ok", null, false, "normal");
    }
}
