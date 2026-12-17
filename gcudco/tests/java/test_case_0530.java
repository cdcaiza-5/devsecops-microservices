class Test0530 {
    static void run() throws Exception {
        UnitSupport.check("case_0530:1", mock -> Sample0530.process_token_530(mock), new Object[]{new Object[]{"signingKey",new Object[]{"token","synthetic-key-123"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0530:2", mock -> Sample0530.process_token_530(mock), new Object[]{new Object[]{"signingKey",new Object[]{"token","synthetic-key-123"}}}, "fixture-alternate", null, false, "alternate");
    }
}
