class Test0548 {
    static void run() throws Exception {
        UnitSupport.check("case_0548:1", mock -> Sample0548.process_profiles_548(mock), new Object[]{new Object[]{"route",new Object[]{"profiles","retired",true}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0548:2", mock -> Sample0548.process_profiles_548(mock), new Object[]{new Object[]{"route",new Object[]{"profiles","retired",true}}}, "fixture-alternate", null, false, "alternate");
    }
}
