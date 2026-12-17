class Test0070 {
    static void run() throws Exception {
        UnitSupport.check("case_0070:1", mock -> Sample0070.process_worker_70(mock,"https://example.invalid/fixture"), new Object[]{new Object[]{"register",new Object[]{"worker","https://example.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0070:2", mock -> Sample0070.process_worker_70(mock,"https://unlisted.invalid/fixture"), new Object[]{new Object[]{"register",new Object[]{"worker","https://unlisted.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
