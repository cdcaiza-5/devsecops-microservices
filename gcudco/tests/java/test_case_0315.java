class Test0315 {
    static void run() throws Exception {
        UnitSupport.check("case_0315:1", mock -> Sample0315.process_thumbnail_315(mock,"https://example.invalid/fixture"), new Object[]{new Object[]{"mockFetch",new Object[]{"https://example.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0315:2", mock -> Sample0315.process_thumbnail_315(mock,"https://unlisted.invalid/fixture"), new Object[]{new Object[]{"mockFetch",new Object[]{"https://unlisted.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
