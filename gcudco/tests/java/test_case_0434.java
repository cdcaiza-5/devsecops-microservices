class Test0434 {
    static void run() throws Exception {
        UnitSupport.check("case_0434:1", mock -> Sample0434.process_library_434(mock,"fixture-report"), new Object[]{new Object[]{"publish",new Object[]{"library"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0434:2", mock -> Sample0434.process_library_434(mock,"failed-fixture"), new Object[]{new Object[]{"publish",new Object[]{"library"}}}, "fixture-ok", null, false, "normal");
    }
}
