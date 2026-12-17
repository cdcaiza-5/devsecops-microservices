class Test0231 {
    static void run() throws Exception {
        UnitSupport.check("case_0231:1", mock -> Sample0231.process_credential_231("fixture-secret"), new Object[]{}, null, "fixture-secret", false, "normal");
        UnitSupport.check("case_0231:2", mock -> Sample0231.process_credential_231("synthetic-private"), new Object[]{}, null, "synthetic-private", false, "normal");
    }
}
