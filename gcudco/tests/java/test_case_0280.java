class Test0280 {
    static void run() throws Exception {
        UnitSupport.check("case_0280:1", mock -> Sample0280.process_inventory_280(mock), new Object[]{new Object[]{"header",new Object[]{"Access-Control-Allow-Origin","*"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0280:2", mock -> Sample0280.process_inventory_280(mock), new Object[]{new Object[]{"header",new Object[]{"Access-Control-Allow-Origin","*"}}}, "fixture-alternate", null, false, "alternate");
    }
}
