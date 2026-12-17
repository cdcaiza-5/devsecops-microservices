class Test0877 {
    static void run() throws Exception {
        UnitSupport.check("case_0877:1", mock -> Sample0877.process_dashboard_877(mock), new Object[]{new Object[]{"header",new Object[]{"Access-Control-Allow-Origin","*"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0877:2", mock -> Sample0877.process_dashboard_877(mock), new Object[]{new Object[]{"header",new Object[]{"Access-Control-Allow-Origin","*"}}}, "fixture-alternate", null, false, "alternate");
    }
}
