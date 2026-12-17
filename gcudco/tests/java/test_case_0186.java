class Test0186 {
    static void run() throws Exception {
        UnitSupport.check("case_0186:1", mock -> Sample0186.process_feed_186(mock,"https://example.invalid/fixture"), new Object[]{new Object[]{"mockImport",new Object[]{"https://example.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0186:2", mock -> Sample0186.process_feed_186(mock,"https://unlisted.invalid/fixture"), new Object[]{new Object[]{"mockImport",new Object[]{"https://unlisted.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
