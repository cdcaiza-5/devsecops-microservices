class Test0982 {
    static void run() throws Exception {
        UnitSupport.check("case_0982:1", mock -> Sample0982.process_policy_982(mock,"fixture-payload"), new Object[]{new Object[]{"setConfig",new Object[]{"policy","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0982:2", mock -> Sample0982.process_policy_982(mock,"untrusted-fixture"), new Object[]{new Object[]{"setConfig",new Object[]{"policy","untrusted-fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
