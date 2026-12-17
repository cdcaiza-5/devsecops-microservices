class Test0911 {
    static void run() throws Exception {
        UnitSupport.check("case_0911:1", mock -> Sample0911.process_application_911(mock,"fixture-user","fixture-id",true), new Object[]{new Object[]{"setField",new Object[]{"application","fixture-id","approved",true}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0911:2", mock -> Sample0911.process_application_911(mock,"fixture-user","fixture-id",true), new Object[]{new Object[]{"setField",new Object[]{"application","fixture-id","approved",true}}}, "fixture-ok", null, false, "normal");
    }
}
