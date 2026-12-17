class Test0402 {
    static void run() throws Exception {
        UnitSupport.check("case_0402:1", mock -> Sample0402.process_api_key_402(mock,"fixture-secret"), new Object[]{new Object[]{"save",new Object[]{"api-key","fixture-secret"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0402:2", mock -> Sample0402.process_api_key_402(mock,"synthetic-private"), new Object[]{new Object[]{"save",new Object[]{"api-key","synthetic-private"}}}, "fixture-ok", null, false, "normal");
    }
}
