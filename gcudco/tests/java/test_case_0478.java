class Test0478 {
    static void run() throws Exception {
        UnitSupport.check("case_0478:1", mock -> Sample0478.process_handler_478(mock,"fixture-error"), new Object[]{new Object[]{"response",new Object[]{500,"fixture-error"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0478:2", mock -> Sample0478.process_handler_478(mock,"synthetic-internal-detail"), new Object[]{new Object[]{"response",new Object[]{500,"synthetic-internal-detail"}}}, "fixture-ok", null, false, "normal");
    }
}
