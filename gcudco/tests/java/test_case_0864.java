class Test0864 {
    static void run() throws Exception {
        UnitSupport.check("case_0864:1", mock -> Sample0864.process_adapter_864(mock,"https://example.invalid/fixture"), new Object[]{new Object[]{"register",new Object[]{"adapter","https://example.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0864:2", mock -> Sample0864.process_adapter_864(mock,"https://unlisted.invalid/fixture"), new Object[]{new Object[]{"register",new Object[]{"adapter","https://unlisted.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
