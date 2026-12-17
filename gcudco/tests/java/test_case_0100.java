class Test0100 {
    static void run() throws Exception {
        UnitSupport.check("case_0100:1", mock -> Sample0100.process_api_100(mock,"fixture-payload"), new Object[]{new Object[]{"response",new Object[]{200,"fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0100:2", mock -> Sample0100.process_api_100(mock,"fixture-payload"), new Object[]{new Object[]{"response",new Object[]{200,"fixture-payload"}}}, "fixture-alternate", null, false, "alternate");
    }
}
