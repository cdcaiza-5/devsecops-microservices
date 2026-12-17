class Test0146 {
    static void run() throws Exception {
        UnitSupport.check("case_0146:1", mock -> Sample0146.process_image_146(mock,"https://example.invalid/fixture"), new Object[]{new Object[]{"mockProxy",new Object[]{"https://example.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0146:2", mock -> Sample0146.process_image_146(mock,"https://unlisted.invalid/fixture"), new Object[]{new Object[]{"mockProxy",new Object[]{"https://unlisted.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
