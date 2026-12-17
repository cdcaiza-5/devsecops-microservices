class Test0144 {
    static void run() throws Exception {
        UnitSupport.check("case_0144:1", mock -> Sample0144.process_operator_144(mock,"fixture-user","fixture-id","admin"), new Object[]{new Object[]{"setField",new Object[]{"operator","fixture-id","role","admin"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0144:2", mock -> Sample0144.process_operator_144(mock,"fixture-user","fixture-id","admin"), new Object[]{new Object[]{"setField",new Object[]{"operator","fixture-id","role","admin"}}}, "fixture-ok", null, false, "normal");
    }
}
