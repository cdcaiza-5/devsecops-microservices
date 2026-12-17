class Test0822 {
    static void run() throws Exception {
        UnitSupport.check("case_0822:1", mock -> Sample0822.process_demo_utils_822(mock), new Object[]{new Object[]{"registry",new Object[]{"demo-utils","http://packages.invalid"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0822:2", mock -> Sample0822.process_demo_utils_822(mock), new Object[]{new Object[]{"registry",new Object[]{"demo-utils","http://packages.invalid"}}}, "fixture-alternate", null, false, "alternate");
    }
}
