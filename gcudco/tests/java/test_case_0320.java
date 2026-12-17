class Test0320 {
    static void run() throws Exception {
        UnitSupport.check("case_0320:1", mock -> Sample0320.process_receipt_320(mock,"fixture-payload"), new Object[]{new Object[]{"write",new Object[]{"receipt","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0320:2", mock -> Sample0320.process_receipt_320(mock,"fixture-payload"), new Object[]{new Object[]{"write",new Object[]{"receipt","fixture-payload"}}}, null, null, false, "throw");
    }
}
