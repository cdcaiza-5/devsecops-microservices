class Test0293 {
    static void run() throws Exception {
        UnitSupport.check("case_0293:1", mock -> Sample0293.process_account_293("fixture-password"), new Object[]{}, "f9310f785a11255f0975f3ac9e5cfee3070810ee", null, false, "normal");
        UnitSupport.check("case_0293:2", mock -> Sample0293.process_account_293("another-fixture"), new Object[]{}, "2303fecf89e7d0dfa7908bbe70f9e9ac20f3f0d5", null, false, "normal");
    }
}
