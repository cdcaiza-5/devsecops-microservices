class Test0266 {
    static void run() throws Exception {
        UnitSupport.check("case_0266:1", mock -> Sample0266.process_worker_266(mock), new Object[]{new Object[]{"configure",new Object[]{"worker","password","training-default"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0266:2", mock -> Sample0266.process_worker_266(mock), new Object[]{new Object[]{"configure",new Object[]{"worker","password","training-default"}}}, "fixture-alternate", null, false, "alternate");
    }
}
