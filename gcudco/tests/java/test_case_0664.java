class Test0664 {
    static void run() throws Exception {
        UnitSupport.check("case_0664:1", mock -> Sample0664.process_session_664("fixture-secret"), new Object[]{}, null, "fixture-secret", false, "normal");
        UnitSupport.check("case_0664:2", mock -> Sample0664.process_session_664("synthetic-private"), new Object[]{}, null, "synthetic-private", false, "normal");
    }
}
