class Test0409 {
    static void run() throws Exception {
        UnitSupport.check("case_0409:1", mock -> Sample0409.process_users_409(mock), new Object[]{new Object[]{"route",new Object[]{"users","v0",true}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0409:2", mock -> Sample0409.process_users_409(mock), new Object[]{new Object[]{"route",new Object[]{"users","v0",true}}}, "fixture-alternate", null, false, "alternate");
    }
}
