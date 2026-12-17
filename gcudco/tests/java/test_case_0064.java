class Test0064 {
    static void run() throws Exception {
        UnitSupport.check("case_0064:1", mock -> Sample0064.process_preview_64(mock,"https://example.invalid/fixture"), new Object[]{new Object[]{"mockFetch",new Object[]{"https://example.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0064:2", mock -> Sample0064.process_preview_64(mock,"https://unlisted.invalid/fixture"), new Object[]{new Object[]{"mockFetch",new Object[]{"https://unlisted.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
