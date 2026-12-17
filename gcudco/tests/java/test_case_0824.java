class Test0824 {
    static void run() throws Exception {
        UnitSupport.check("case_0824:1", mock -> Sample0824.process_checkout_824(mock,"fixture-error"), new Object[]{new Object[]{"response",new Object[]{500,"fixture-error"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0824:2", mock -> Sample0824.process_checkout_824(mock,"synthetic-internal-detail"), new Object[]{new Object[]{"response",new Object[]{500,"synthetic-internal-detail"}}}, "fixture-ok", null, false, "normal");
    }
}
