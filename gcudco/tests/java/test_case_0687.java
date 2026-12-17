class Test0687 {
    static void run() throws Exception {
        UnitSupport.check("case_0687:1", mock -> Sample0687.process_credential_687(mock,"fixture-secret"), new Object[]{new Object[]{"save",new Object[]{"credential","fixture-secret"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0687:2", mock -> Sample0687.process_credential_687(mock,"synthetic-private"), new Object[]{new Object[]{"save",new Object[]{"credential","synthetic-private"}}}, "fixture-ok", null, false, "normal");
    }
}
