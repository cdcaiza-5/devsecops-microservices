class Test0499 {
    static void run() throws Exception {
        UnitSupport.check("case_0499:1", mock -> Sample0499.process_demo_client_499(mock), new Object[]{new Object[]{"dependency",new Object[]{"demo-client","*"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0499:2", mock -> Sample0499.process_demo_client_499(mock), new Object[]{new Object[]{"dependency",new Object[]{"demo-client","*"}}}, "fixture-alternate", null, false, "alternate");
    }
}
