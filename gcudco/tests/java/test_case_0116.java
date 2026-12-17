class Test0116 {
    static void run() throws Exception {
        UnitSupport.check("case_0116:1", mock -> Sample0116.process_api_116(mock), new Object[]{new Object[]{"header",new Object[]{"Access-Control-Allow-Origin","*"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0116:2", mock -> Sample0116.process_api_116(mock), new Object[]{new Object[]{"header",new Object[]{"Access-Control-Allow-Origin","*"}}}, "fixture-alternate", null, false, "alternate");
    }
}
