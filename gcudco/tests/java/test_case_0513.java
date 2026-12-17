class Test0513 {
    static void run() throws Exception {
        UnitSupport.check("case_0513:1", mock -> Sample0513.process_events_513(mock,3), new Object[]{new Object[]{"page",new Object[]{"events",3}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0513:2", mock -> Sample0513.process_events_513(mock,11), new Object[]{new Object[]{"page",new Object[]{"events",11}}}, "fixture-ok", null, false, "normal");
    }
}
