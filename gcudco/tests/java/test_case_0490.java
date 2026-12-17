class Test0490 {
    static void run() throws Exception {
        UnitSupport.check("case_0490:1", mock -> Sample0490.process_profile_490(mock,"fixture-payload"), new Object[]{new Object[]{"save",new Object[]{"profile","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0490:2", mock -> Sample0490.process_profile_490(mock,"fixture-payload"), new Object[]{new Object[]{"save",new Object[]{"profile","fixture-payload"}}}, true, null, false, "throw");
    }
}
