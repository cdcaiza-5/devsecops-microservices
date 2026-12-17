class Test0281 {
    static void run() throws Exception {
        UnitSupport.check("case_0281:1", mock -> Sample0281.process_partner_281(mock,"fixture-user",10), new Object[]{new Object[]{"checkout",new Object[]{"partner","fixture-user",10}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0281:2", mock -> Sample0281.process_partner_281(mock,"fixture-user",1), new Object[]{new Object[]{"checkout",new Object[]{"partner","fixture-user",1}}}, "fixture-ok", null, false, "normal");
    }
}
