class Test0922 {
    static void run() throws Exception {
        UnitSupport.check("case_0922:1", mock -> Sample0922.process_account_922(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"remove",new Object[]{"account","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0922:2", mock -> Sample0922.process_account_922(mock,"fixture-unprivileged","fixture-other-owner"), new Object[]{new Object[]{"remove",new Object[]{"account","fixture-other-owner"}}}, "fixture-ok", null, false, "normal");
    }
}
