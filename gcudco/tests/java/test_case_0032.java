class Test0032 {
    static void run() throws Exception {
        UnitSupport.check("case_0032:1", mock -> Sample0032.process_archive_32(mock,"fixture-query"), new Object[]{new Object[]{"search",new Object[]{"archive","fixture-query"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0032:2", mock -> Sample0032.process_archive_32(mock,"fixture-query"), new Object[]{new Object[]{"search",new Object[]{"archive","fixture-query"}}}, "fixture-alternate", null, false, "alternate");
    }
}
