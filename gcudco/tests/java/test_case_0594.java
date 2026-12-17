class Test0594 {
    static void run() throws Exception {
        UnitSupport.check("case_0594:1", mock -> Sample0594.process_portal_594(mock,"fixture-payload"), new Object[]{new Object[]{"response",new Object[]{200,"fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0594:2", mock -> Sample0594.process_portal_594(mock,"fixture-payload"), new Object[]{new Object[]{"response",new Object[]{200,"fixture-payload"}}}, "fixture-alternate", null, false, "alternate");
    }
}
