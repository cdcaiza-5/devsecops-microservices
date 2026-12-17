class Test0400 {
    static void run() throws Exception {
        UnitSupport.check("case_0400:1", mock -> Sample0400.process_access_400("fixture-message"), new Object[]{}, null, "event: fixture-message", false, "normal");
        UnitSupport.check("case_0400:2", mock -> Sample0400.process_access_400("first\nsecond"), new Object[]{}, null, "event: first\nsecond", false, "normal");
    }
}
