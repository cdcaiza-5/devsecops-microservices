class Test0769 {
    static void run() throws Exception {
        UnitSupport.check("case_0769:1", mock -> Sample0769.process_items_769(mock.statement(),"fixture-value"), new Object[]{new Object[]{"query",new Object[]{"SELECT * FROM items ORDER BY fixture-value"}}}, null, null, false, "normal");
        UnitSupport.check("case_0769:2", mock -> Sample0769.process_items_769(mock.statement(),"fixture_unknown"), new Object[]{new Object[]{"query",new Object[]{"SELECT * FROM items ORDER BY fixture_unknown"}}}, null, null, false, "normal");
    }
}
