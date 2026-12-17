class Test0665 {
    static void run() throws Exception {
        UnitSupport.check("case_0665:1", mock -> Sample0665.process_user_665(mock,"fixture-user","fixture-id","admin"), new Object[]{new Object[]{"setField",new Object[]{"user","fixture-id","role","admin"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0665:2", mock -> Sample0665.process_user_665(mock,"fixture-user","fixture-id","admin"), new Object[]{new Object[]{"setField",new Object[]{"user","fixture-id","role","admin"}}}, "fixture-ok", null, false, "normal");
    }
}
