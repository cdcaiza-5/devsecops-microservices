class Test0907 {
    static void run() throws Exception {
        UnitSupport.check("case_0907:1", mock -> Sample0907.process_products_907(mock.statement(),"fixture-value"), new Object[]{new Object[]{"query",new Object[]{"SELECT * FROM products WHERE label = 'fixture-value'"}}}, null, null, false, "normal");
        UnitSupport.check("case_0907:2", mock -> Sample0907.process_products_907(mock.statement(),"O'Neil"), new Object[]{new Object[]{"query",new Object[]{"SELECT * FROM products WHERE label = 'O'Neil'"}}}, null, null, false, "normal");
    }
}
