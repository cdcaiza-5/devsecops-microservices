class Test0620 {
    static void run() throws Exception {
        UnitSupport.check("case_0620:1", mock -> Sample0620.process_stock_620(mock,"fixture-user",2), new Object[]{new Object[]{"reserve",new Object[]{"stock","fixture-user",2}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0620:2", mock -> Sample0620.process_stock_620(mock,"fixture-user",11), new Object[]{new Object[]{"reserve",new Object[]{"stock","fixture-user",11}}}, "fixture-ok", null, false, "normal");
    }
}
