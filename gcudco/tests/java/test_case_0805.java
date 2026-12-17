class Test0805 {
    static void run() throws Exception {
        UnitSupport.check("case_0805:1", mock -> Sample0805.process_catalog_805(mock), new Object[]{new Object[]{"configure",new Object[]{"catalog","debug",true}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0805:2", mock -> Sample0805.process_catalog_805(mock), new Object[]{new Object[]{"configure",new Object[]{"catalog","debug",true}}}, "fixture-alternate", null, false, "alternate");
    }
}
