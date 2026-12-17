class Test0863 {
    static void run() throws Exception {
        UnitSupport.check("case_0863:1", mock -> Sample0863.process_reference_863(mock,"https://example.invalid/fixture"), new Object[]{new Object[]{"mockFollow",new Object[]{"https://example.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0863:2", mock -> Sample0863.process_reference_863(mock,"https://unlisted.invalid/fixture"), new Object[]{new Object[]{"mockFollow",new Object[]{"https://unlisted.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
