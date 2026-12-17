class Test0756 {
    static void run() throws Exception {
        UnitSupport.check("case_0756:1", mock -> Sample0756.process_orders_756(mock.statement(),"fixture-value"), new Object[]{new Object[]{"query",new Object[]{"SELECT * FROM orders ORDER BY fixture-value"}}}, null, null, false, "normal");
        UnitSupport.check("case_0756:2", mock -> Sample0756.process_orders_756(mock.statement(),"fixture_unknown"), new Object[]{new Object[]{"query",new Object[]{"SELECT * FROM orders ORDER BY fixture_unknown"}}}, null, null, false, "normal");
    }
}
