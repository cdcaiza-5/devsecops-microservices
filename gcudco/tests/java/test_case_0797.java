class Test0797 {
    static void run() throws Exception {
        UnitSupport.check("case_0797:1", mock -> Sample0797.process_module_797(mock,"fixture-report"), new Object[]{new Object[]{"publish",new Object[]{"module"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0797:2", mock -> Sample0797.process_module_797(mock,"failed-fixture"), new Object[]{new Object[]{"publish",new Object[]{"module"}}}, "fixture-ok", null, false, "normal");
    }
}
