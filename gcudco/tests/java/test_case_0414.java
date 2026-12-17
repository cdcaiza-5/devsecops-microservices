class Test0414 {
    static void run() throws Exception {
        UnitSupport.check("case_0414:1", mock -> Sample0414.process_build_414(mock,"fixture-package"), new Object[]{new Object[]{"approveDependency",new Object[]{"fixture-package"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0414:2", mock -> Sample0414.process_build_414(mock,"fixture-package"), new Object[]{new Object[]{"approveDependency",new Object[]{"fixture-package"}}}, "fixture-alternate", null, false, "alternate");
    }
}
