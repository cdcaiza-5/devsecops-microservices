class Test0112 {
    static void run() throws Exception {
        UnitSupport.check("case_0112:1", mock -> Sample0112.process_policy_112(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"remove",new Object[]{"policy","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0112:2", mock -> Sample0112.process_policy_112(mock,"fixture-unprivileged","fixture-other-owner"), new Object[]{new Object[]{"remove",new Object[]{"policy","fixture-other-owner"}}}, "fixture-ok", null, false, "normal");
    }
}
