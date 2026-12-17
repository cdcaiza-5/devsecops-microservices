class Test0622 {
    static void run() throws Exception {
        UnitSupport.check("case_0622:1", mock -> Sample0622.process_worker_622(mock), new Object[]{new Object[]{"configure",new Object[]{"worker","debug",true}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0622:2", mock -> Sample0622.process_worker_622(mock), new Object[]{new Object[]{"configure",new Object[]{"worker","debug",true}}}, "fixture-alternate", null, false, "alternate");
    }
}
