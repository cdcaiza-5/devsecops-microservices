class Test0292 {
    static void run() throws Exception {
        UnitSupport.check("case_0292:1", mock -> Sample0292.process_invite_292(mock,"fixture-user","fixture@example.invalid"), new Object[]{new Object[]{"referral",new Object[]{"invite","fixture-user","fixture@example.invalid"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0292:2", mock -> Sample0292.process_invite_292(mock,"fixture-user","fixture@example.invalid"), new Object[]{new Object[]{"referral",new Object[]{"invite","fixture-user","fixture@example.invalid"}}}, "fixture-alternate", null, false, "alternate");
    }
}
