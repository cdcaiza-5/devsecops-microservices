class Test0048 {
    static void run() throws Exception {
        UnitSupport.check("case_0048:1", mock -> Sample0048.process_import_48(mock,"fixture-payload"), new Object[]{new Object[]{"parse",new Object[]{"fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0048:2", mock -> Sample0048.process_import_48(mock,"fixture-payload"), new Object[]{new Object[]{"parse",new Object[]{"fixture-payload"}}}, "java.lang.Exception: fixture-error", null, false, "throw");
    }
}
