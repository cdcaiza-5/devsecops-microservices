class Test0671 {
    static void run() throws Exception {
        UnitSupport.check("case_0671:1", mock -> Sample0671.process_gateway_671(mock), new Object[]{new Object[]{"deploy",new Object[]{"gateway","unknown"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0671:2", mock -> Sample0671.process_gateway_671(mock), new Object[]{new Object[]{"deploy",new Object[]{"gateway","unknown"}}}, "fixture-alternate", null, false, "alternate");
    }
}
