class Test0531 {
    static void run() throws Exception {
        UnitSupport.check("case_0531:1", mock -> Sample0531.process_invoice_531(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"get",new Object[]{"invoice","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0531:2", mock -> Sample0531.process_invoice_531(mock,"fixture-unprivileged","fixture-other-owner"), new Object[]{new Object[]{"get",new Object[]{"invoice","fixture-other-owner"}}}, "fixture-ok", null, false, "normal");
    }
}
