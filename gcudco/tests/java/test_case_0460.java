class Test0460 {
    static void run() throws Exception {
        UnitSupport.check("case_0460:1", mock -> Sample0460.process_request_460(mock,"fixture-id"), new Object[]{new Object[]{"complete",new Object[]{"request","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0460:2", mock -> Sample0460.process_request_460(mock,"fixture-id"), new Object[]{new Object[]{"complete",new Object[]{"request","fixture-id"}}}, "fixture-alternate", null, false, "alternate");
    }
}
