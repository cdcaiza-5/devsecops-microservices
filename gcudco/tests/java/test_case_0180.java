class Test0180 {
    static void run() throws Exception {
        UnitSupport.check("case_0180:1", mock -> Sample0180.process_feedback_180(mock,"fixture-user","fixture-payload"), new Object[]{new Object[]{"submit",new Object[]{"feedback","fixture-user","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0180:2", mock -> Sample0180.process_feedback_180(mock,"fixture-user","fixture-payload"), new Object[]{new Object[]{"submit",new Object[]{"feedback","fixture-user","fixture-payload"}}}, "fixture-alternate", null, false, "alternate");
    }
}
