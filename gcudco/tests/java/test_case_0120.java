class Test0120 {
    static void run() throws Exception {
        UnitSupport.check("case_0120:1", mock -> Sample0120.process_preview_120(mock,"fixture-token"), new Object[]{new Object[]{"cookie",new Object[]{"preview","fixture-token",false}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0120:2", mock -> Sample0120.process_preview_120(mock,"fixture-token"), new Object[]{new Object[]{"cookie",new Object[]{"preview","fixture-token",false}}}, "fixture-alternate", null, false, "alternate");
    }
}
