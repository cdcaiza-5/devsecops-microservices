class Test0310 {
    static void run() throws Exception {
        UnitSupport.check("case_0310:1", mock -> Sample0310.process_form_310(mock,"fixture-payload"), new Object[]{new Object[]{"parse",new Object[]{"fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0310:2", mock -> Sample0310.process_form_310(mock,"fixture-payload"), new Object[]{new Object[]{"parse",new Object[]{"fixture-payload"}}}, "java.lang.Exception: fixture-error", null, false, "throw");
    }
}
