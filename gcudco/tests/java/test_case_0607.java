class Test0607 {
    static void run() throws Exception {
        UnitSupport.check("case_0607:1", mock -> Sample0607.process_report_607(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"remove",new Object[]{"report","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0607:2", mock -> Sample0607.process_report_607(mock,"fixture-unprivileged","fixture-other-owner"), new Object[]{new Object[]{"remove",new Object[]{"report","fixture-other-owner"}}}, "fixture-ok", null, false, "normal");
    }
}
