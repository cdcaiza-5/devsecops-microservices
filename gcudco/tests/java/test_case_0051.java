class Test0051 {
    static void run() throws Exception {
        UnitSupport.check("case_0051:1", mock -> Sample0051.process_attachment_51(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"remove",new Object[]{"attachment","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0051:2", mock -> Sample0051.process_attachment_51(mock,"fixture-unprivileged","fixture-other-owner"), new Object[]{new Object[]{"remove",new Object[]{"attachment","fixture-other-owner"}}}, "fixture-ok", null, false, "normal");
    }
}
