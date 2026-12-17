class Test0616 {
    static void run() throws Exception {
        UnitSupport.check("case_0616:1", mock -> Sample0616.process_policy_616(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"remove",new Object[]{"policy","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0616:2", mock -> Sample0616.process_policy_616(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"remove",new Object[]{"policy","fixture-id"}}}, "fixture-alternate", null, false, "alternate");
    }
}
