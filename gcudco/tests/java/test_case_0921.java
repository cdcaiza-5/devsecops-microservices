class Test0921 {
    static void run() throws Exception {
        UnitSupport.check("case_0921:1", mock -> Sample0921.process_review_921(mock,"fixture-user","fixture-payload"), new Object[]{new Object[]{"submit",new Object[]{"review","fixture-user","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0921:2", mock -> Sample0921.process_review_921(mock,"fixture-user","fixture-payload"), new Object[]{new Object[]{"submit",new Object[]{"review","fixture-user","fixture-payload"}}}, "fixture-alternate", null, false, "alternate");
    }
}
