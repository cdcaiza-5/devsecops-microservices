class Test0175 {
    static void run() throws Exception {
        UnitSupport.check("case_0175:1", mock -> Sample0175.process_receipt_175(mock), new Object[]{new Object[]{"signingKey",new Object[]{"receipt","synthetic-key-123"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0175:2", mock -> Sample0175.process_receipt_175(mock), new Object[]{new Object[]{"signingKey",new Object[]{"receipt","synthetic-key-123"}}}, "fixture-alternate", null, false, "alternate");
    }
}
