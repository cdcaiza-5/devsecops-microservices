class Test0304 {
    static void run() throws Exception {
        UnitSupport.check("case_0304:1", mock -> Sample0304.process_export_304(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"download",new Object[]{"export","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0304:2", mock -> Sample0304.process_export_304(mock,"fixture-unprivileged","fixture-other-owner"), new Object[]{new Object[]{"download",new Object[]{"export","fixture-other-owner"}}}, "fixture-ok", null, false, "normal");
    }
}
