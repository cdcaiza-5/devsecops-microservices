class Test0766 {
    static void run() throws Exception {
        UnitSupport.check("case_0766:1", mock -> Sample0766.process_invoice_766(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"authorized",new Object[]{"fixture-user","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0766:2", mock -> Sample0766.process_invoice_766(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"authorized",new Object[]{"fixture-user","fixture-id"}}}, true, null, false, "throw");
    }
}
