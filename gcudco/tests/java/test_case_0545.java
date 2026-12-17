class Test0545 {
    static void run() throws Exception {
        UnitSupport.check("case_0545:1", mock -> Sample0545.process_feed_545(mock,"fixture-payload"), new Object[]{new Object[]{"parse",new Object[]{"fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0545:2", mock -> Sample0545.process_feed_545(mock,"xxxxxxxxxxxx"), new Object[]{new Object[]{"parse",new Object[]{"xxxxxxxxxxxx"}}}, "fixture-ok", null, false, "normal");
    }
}
