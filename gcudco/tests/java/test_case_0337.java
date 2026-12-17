class Test0337 {
    static void run() throws Exception {
        UnitSupport.check("case_0337:1", mock -> Sample0337.process_document_337(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"authorized",new Object[]{"fixture-user","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0337:2", mock -> Sample0337.process_document_337(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"authorized",new Object[]{"fixture-user","fixture-id"}}}, true, null, false, "throw");
    }
}
