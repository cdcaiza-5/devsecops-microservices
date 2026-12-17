class Test0741 {
    static void run() throws Exception {
        UnitSupport.check("case_0741:1", mock -> Sample0741.process_invoice_741(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"get",new Object[]{"invoice","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0741:2", mock -> Sample0741.process_invoice_741(mock,"fixture-unprivileged","fixture-other-owner"), new Object[]{new Object[]{"get",new Object[]{"invoice","fixture-other-owner"}}}, "fixture-ok", null, false, "normal");
    }
}
