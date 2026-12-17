class Test0445 {
    static void run() throws Exception {
        UnitSupport.check("case_0445:1", mock -> Sample0445.process_notification_445(mock,"https://example.invalid/fixture"), new Object[]{new Object[]{"mockCallback",new Object[]{"https://example.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0445:2", mock -> Sample0445.process_notification_445(mock,"https://unlisted.invalid/fixture"), new Object[]{new Object[]{"mockCallback",new Object[]{"https://unlisted.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
