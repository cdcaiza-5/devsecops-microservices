class Test0523 {
    static void run() throws Exception {
        UnitSupport.check("case_0523:1", mock -> Sample0523.process_products_523(mock,3), new Object[]{new Object[]{"page",new Object[]{"products",3}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0523:2", mock -> Sample0523.process_products_523(mock,11), new Object[]{new Object[]{"page",new Object[]{"products",11}}}, "fixture-ok", null, false, "normal");
    }
}
