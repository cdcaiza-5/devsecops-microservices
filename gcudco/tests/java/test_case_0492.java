class Test0492 {
    static void run() throws Exception {
        UnitSupport.check("case_0492:1", mock -> Sample0492.process_template_492(mock,"fixture-artifact"), new Object[]{new Object[]{"importData",new Object[]{"template","fixture-artifact"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0492:2", mock -> Sample0492.process_template_492(mock,"unsigned-fixture"), new Object[]{new Object[]{"importData",new Object[]{"template","unsigned-fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
