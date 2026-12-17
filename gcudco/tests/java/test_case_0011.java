class Test0011 {
    static void run() throws Exception {
        UnitSupport.check("case_0011:1", mock -> Sample0011.process_settings_11(mock,"fixture-payload"), new Object[]{new Object[]{"save",new Object[]{"settings","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0011:2", mock -> Sample0011.process_settings_11(mock,"fixture-payload"), new Object[]{new Object[]{"save",new Object[]{"settings","fixture-payload"}}}, true, null, false, "throw");
    }
}
