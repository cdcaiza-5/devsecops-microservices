class Test0909 {
    static void run() throws Exception {
        UnitSupport.check("case_0909:1", mock -> Sample0909.process_attachment_909(mock,"fixture.txt"), new Object[]{new Object[]{"read",new Object[]{"fixtures/fixture.txt"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0909:2", mock -> Sample0909.process_attachment_909(mock,"unlisted-fixture.txt"), new Object[]{new Object[]{"read",new Object[]{"fixtures/unlisted-fixture.txt"}}}, "fixture-ok", null, false, "normal");
    }
}
