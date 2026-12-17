class Test0553 {
    static void run() throws Exception {
        UnitSupport.check("case_0553:1", mock -> Sample0553.process_document_553(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"get",new Object[]{"document","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0553:2", mock -> Sample0553.process_document_553(mock,"fixture-unprivileged","fixture-other-owner"), new Object[]{new Object[]{"get",new Object[]{"document","fixture-other-owner"}}}, "fixture-ok", null, false, "normal");
    }
}
