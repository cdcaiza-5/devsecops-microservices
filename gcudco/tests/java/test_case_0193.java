class Test0193 {
    static void run() throws Exception {
        UnitSupport.check("case_0193:1", mock -> Sample0193.process_refund_193(mock,"fixture-id"), new Object[]{new Object[]{"complete",new Object[]{"refund","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0193:2", mock -> Sample0193.process_refund_193(mock,"fixture-id"), new Object[]{new Object[]{"complete",new Object[]{"refund","fixture-id"}}}, "fixture-alternate", null, false, "alternate");
    }
}
