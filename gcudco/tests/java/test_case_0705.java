class Test0705 {
    static void run() throws Exception {
        UnitSupport.check("case_0705:1", mock -> Sample0705.process_reward_705(mock,"fixture-user","fixture@example.invalid"), new Object[]{new Object[]{"referral",new Object[]{"reward","fixture-user","fixture@example.invalid"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0705:2", mock -> Sample0705.process_reward_705(mock,"fixture-user","fixture@example.invalid"), new Object[]{new Object[]{"referral",new Object[]{"reward","fixture-user","fixture@example.invalid"}}}, "fixture-alternate", null, false, "alternate");
    }
}
