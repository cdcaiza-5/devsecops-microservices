class Test0375 {
    static void run() throws Exception {
        UnitSupport.check("case_0375:1", mock -> Sample0375.process_product_375(mock,"fixture-user",2), new Object[]{new Object[]{"purchase",new Object[]{"product","fixture-user",2}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0375:2", mock -> Sample0375.process_product_375(mock,"fixture-user",2), new Object[]{new Object[]{"purchase",new Object[]{"product","fixture-user",2}}}, "fixture-alternate", null, false, "alternate");
    }
}
