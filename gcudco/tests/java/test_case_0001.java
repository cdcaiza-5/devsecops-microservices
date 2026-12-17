class Test0001 {
    static void run() throws Exception {
        UnitSupport.check("case_0001:1", mock -> Sample0001.process_resource_1(mock,"https://example.invalid/fixture"), new Object[]{new Object[]{"mockFollow",new Object[]{"https://example.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0001:2", mock -> Sample0001.process_resource_1(mock,"https://unlisted.invalid/fixture"), new Object[]{new Object[]{"mockFollow",new Object[]{"https://unlisted.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
