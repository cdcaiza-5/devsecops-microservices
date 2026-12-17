class Test0850 {
    static void run() throws Exception {
        UnitSupport.check("case_0850:1", mock -> Sample0850.process_release_850(mock,"fixture-package"), new Object[]{new Object[]{"approveDependency",new Object[]{"fixture-package"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0850:2", mock -> Sample0850.process_release_850(mock,"fixture-package"), new Object[]{new Object[]{"approveDependency",new Object[]{"fixture-package"}}}, "fixture-alternate", null, false, "alternate");
    }
}
