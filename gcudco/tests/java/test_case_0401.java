class Test0401 {
    static void run() throws Exception {
        UnitSupport.check("case_0401:1", mock -> Sample0401.process_export_401(mock,"fixture.txt"), new Object[]{new Object[]{"read",new Object[]{"fixtures/fixture.txt"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0401:2", mock -> Sample0401.process_export_401(mock,"unlisted-fixture.txt"), new Object[]{new Object[]{"read",new Object[]{"fixtures/unlisted-fixture.txt"}}}, "fixture-ok", null, false, "normal");
    }
}
