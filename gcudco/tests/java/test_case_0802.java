class Test0802 {
    static void run() throws Exception {
        UnitSupport.check("case_0802:1", mock -> Sample0802.process_workspace_802(mock,"fixture-user","fixture@example.invalid"), new Object[]{new Object[]{"invite",new Object[]{"workspace","fixture@example.invalid"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0802:2", mock -> Sample0802.process_workspace_802(mock,"fixture-unprivileged","fixture@example.invalid"), new Object[]{new Object[]{"invite",new Object[]{"workspace","fixture@example.invalid"}}}, "fixture-ok", null, false, "normal");
    }
}
