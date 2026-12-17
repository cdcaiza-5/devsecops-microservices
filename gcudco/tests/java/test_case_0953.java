class Test0953 {
    static void run() throws Exception {
        UnitSupport.check("case_0953:1", mock -> Sample0953.process_categories_953(mock.statement(),"fixture-value"), new Object[]{new Object[]{"query",new Object[]{"SELECT * FROM categories WHERE name LIKE '%fixture-value%'"}}}, null, null, false, "normal");
        UnitSupport.check("case_0953:2", mock -> Sample0953.process_categories_953(mock.statement(),"O'Neil"), new Object[]{new Object[]{"query",new Object[]{"SELECT * FROM categories WHERE name LIKE '%O'Neil%'"}}}, null, null, false, "normal");
    }
}
