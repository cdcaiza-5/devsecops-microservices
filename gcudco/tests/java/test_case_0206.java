class Test0206 {
    static void run() throws Exception {
        UnitSupport.check("case_0206:1", mock -> Sample0206.process_project_206(mock,"fixture-tenant","fixture-id"), new Object[]{new Object[]{"get",new Object[]{"project","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0206:2", mock -> Sample0206.process_project_206(mock,"fixture-other-tenant","fixture-id"), new Object[]{new Object[]{"get",new Object[]{"project","fixture-id"}}}, "fixture-ok", null, false, "normal");
    }
}
