class Test0730 {
    static void run() throws Exception {
        UnitSupport.check("case_0730:1", mock -> Sample0730.process_logs_730(mock,"fixture-user"), new Object[]{new Object[]{"exportAll",new Object[]{"logs"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0730:2", mock -> Sample0730.process_logs_730(mock,"fixture-user"), new Object[]{new Object[]{"exportAll",new Object[]{"logs"}}}, "fixture-alternate", null, false, "alternate");
    }
}
