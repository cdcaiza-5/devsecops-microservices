class Test0609 {
    static void run() throws Exception {
        UnitSupport.check("case_0609:1", mock -> Sample0609.process_announcement_609(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"remove",new Object[]{"announcement","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0609:2", mock -> Sample0609.process_announcement_609(mock,"fixture-unprivileged","fixture-other-owner"), new Object[]{new Object[]{"remove",new Object[]{"announcement","fixture-other-owner"}}}, "fixture-ok", null, false, "normal");
    }
}
