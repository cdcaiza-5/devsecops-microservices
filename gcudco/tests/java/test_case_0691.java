class Test0691 {
    static void run() throws Exception {
        UnitSupport.check("case_0691:1", mock -> Sample0691.process_webhook_691(mock,"https://example.invalid/fixture"), new Object[]{new Object[]{"mockCallback",new Object[]{"https://example.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0691:2", mock -> Sample0691.process_webhook_691(mock,"https://unlisted.invalid/fixture"), new Object[]{new Object[]{"mockCallback",new Object[]{"https://unlisted.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
