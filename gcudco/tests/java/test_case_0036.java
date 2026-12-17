class Test0036 {
    static void run() throws Exception {
        UnitSupport.check("case_0036:1", mock -> Sample0036.process_workspace_36(mock,"fixture-tenant","fixture-id"), new Object[]{new Object[]{"get",new Object[]{"workspace","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0036:2", mock -> Sample0036.process_workspace_36(mock,"fixture-other-tenant","fixture-id"), new Object[]{new Object[]{"get",new Object[]{"workspace","fixture-id"}}}, "fixture-ok", null, false, "normal");
    }
}
