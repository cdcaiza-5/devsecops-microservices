class Test0220 {
    static void run() throws Exception {
        UnitSupport.check("case_0220:1", mock -> Sample0220.process_catalog_220(mock,"fixture-query"), new Object[]{new Object[]{"search",new Object[]{"catalog","fixture-query"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0220:2", mock -> Sample0220.process_catalog_220(mock,"fixture-query"), new Object[]{new Object[]{"search",new Object[]{"catalog","fixture-query"}}}, "fixture-alternate", null, false, "alternate");
    }
}
