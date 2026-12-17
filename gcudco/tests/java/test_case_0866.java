class Test0866 {
    static void run() throws Exception {
        UnitSupport.check("case_0866:1", mock -> Sample0866.process_request_866(mock,"fixture-user","member","fixture-id"), new Object[]{}, null, null, false, "normal");
        UnitSupport.check("case_0866:2", mock -> Sample0866.process_request_866(mock,"fixture-unprivileged","admin","fixture-id"), new Object[]{new Object[]{"approve",new Object[]{"request","fixture-id","fixture-unprivileged"}}}, "fixture-ok", null, false, "normal");
    }
}
