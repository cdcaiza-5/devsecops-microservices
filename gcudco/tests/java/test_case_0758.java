class Test0758 {
    static void run() throws Exception {
        UnitSupport.check("case_0758:1", mock -> Sample0758.process_receipt_758(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"download",new Object[]{"receipt","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0758:2", mock -> Sample0758.process_receipt_758(mock,"fixture-unprivileged","fixture-other-owner"), new Object[]{new Object[]{"download",new Object[]{"receipt","fixture-other-owner"}}}, "fixture-ok", null, false, "normal");
    }
}
