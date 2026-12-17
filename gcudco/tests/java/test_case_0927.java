class Test0927 {
    static void run() throws Exception {
        UnitSupport.check("case_0927:1", mock -> Sample0927.process_service_927(mock), new Object[]{new Object[]{"configure",new Object[]{"service","debug",true}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0927:2", mock -> Sample0927.process_service_927(mock), new Object[]{new Object[]{"configure",new Object[]{"service","debug",true}}}, "fixture-alternate", null, false, "alternate");
    }
}
