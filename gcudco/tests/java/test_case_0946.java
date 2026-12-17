class Test0946 {
    static void run() throws Exception {
        UnitSupport.check("case_0946:1", mock -> Sample0946.process_gateway_946(mock), new Object[]{new Object[]{"header",new Object[]{"Access-Control-Allow-Origin","*"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0946:2", mock -> Sample0946.process_gateway_946(mock), new Object[]{new Object[]{"header",new Object[]{"Access-Control-Allow-Origin","*"}}}, "fixture-alternate", null, false, "alternate");
    }
}
