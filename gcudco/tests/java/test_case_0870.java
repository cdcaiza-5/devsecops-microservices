class Test0870 {
    static void run() throws Exception {
        UnitSupport.check("case_0870:1", mock -> Sample0870.process_order_870(mock,"fixture-tenant"), new Object[]{new Object[]{"all",new Object[]{"order"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0870:2", mock -> Sample0870.process_order_870(mock,"fixture-other-tenant"), new Object[]{new Object[]{"all",new Object[]{"order"}}}, "fixture-ok", null, false, "normal");
    }
}
