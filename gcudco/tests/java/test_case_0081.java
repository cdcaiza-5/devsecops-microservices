class Test0081 {
    static void run() throws Exception {
        UnitSupport.check("case_0081:1", mock -> Sample0081.process_document_81(mock,"https://example.invalid/fixture"), new Object[]{new Object[]{"mockProxy",new Object[]{"https://example.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0081:2", mock -> Sample0081.process_document_81(mock,"https://unlisted.invalid/fixture"), new Object[]{new Object[]{"mockProxy",new Object[]{"https://unlisted.invalid/fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
