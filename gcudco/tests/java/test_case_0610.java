class Test0610 {
    static void run() throws Exception {
        UnitSupport.check("case_0610:1", mock -> Sample0610.process_profile_610(mock,"fixture-tenant"), new Object[]{new Object[]{"all",new Object[]{"profile"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0610:2", mock -> Sample0610.process_profile_610(mock,"fixture-other-tenant"), new Object[]{new Object[]{"all",new Object[]{"profile"}}}, "fixture-ok", null, false, "normal");
    }
}
