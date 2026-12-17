class Test0060 {
    static void run() throws Exception {
        UnitSupport.check("case_0060:1", mock -> Sample0060.process_customer_60(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"getFull",new Object[]{"customer","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0060:2", mock -> Sample0060.process_customer_60(mock,"fixture-unprivileged","fixture-other-owner"), new Object[]{new Object[]{"getFull",new Object[]{"customer","fixture-other-owner"}}}, "fixture-ok", null, false, "normal");
    }
}
