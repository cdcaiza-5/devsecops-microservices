class Test0479 {
    static void run() throws Exception {
        UnitSupport.check("case_0479:1", mock -> Sample0479.process_extension_479(mock,"fixture-artifact"), new Object[]{new Object[]{"importData",new Object[]{"extension","fixture-artifact"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0479:2", mock -> Sample0479.process_extension_479(mock,"unsigned-fixture"), new Object[]{new Object[]{"importData",new Object[]{"extension","unsigned-fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
