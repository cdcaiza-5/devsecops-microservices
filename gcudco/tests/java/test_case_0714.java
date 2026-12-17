class Test0714 {
    static void run() throws Exception {
        UnitSupport.check("case_0714:1", mock -> Sample0714.process_member_714(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"getFull",new Object[]{"member","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0714:2", mock -> Sample0714.process_member_714(mock,"fixture-unprivileged","fixture-other-owner"), new Object[]{new Object[]{"getFull",new Object[]{"member","fixture-other-owner"}}}, "fixture-ok", null, false, "normal");
    }
}
