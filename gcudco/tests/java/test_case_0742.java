class Test0742 {
    static void run() throws Exception {
        UnitSupport.check("case_0742:1", mock -> Sample0742.process_catalog_742(mock,"https://example.invalid/fixture"), new Object[]{new Object[]{"mockImport",new Object[]{"https://example.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0742:2", mock -> Sample0742.process_catalog_742(mock,"https://unlisted.invalid/fixture"), new Object[]{new Object[]{"mockImport",new Object[]{"https://unlisted.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
