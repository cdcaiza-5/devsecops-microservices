class Test0043 {
    static void run() throws Exception {
        UnitSupport.check("case_0043:1", mock -> Sample0043.process_search_43(mock,"fixture-error"), new Object[]{new Object[]{"response",new Object[]{500,"fixture-error"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0043:2", mock -> Sample0043.process_search_43(mock,"synthetic-internal-detail"), new Object[]{new Object[]{"response",new Object[]{500,"synthetic-internal-detail"}}}, "fixture-ok", null, false, "normal");
    }
}
