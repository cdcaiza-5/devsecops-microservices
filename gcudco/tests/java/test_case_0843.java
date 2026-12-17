class Test0843 {
    static void run() throws Exception {
        UnitSupport.check("case_0843:1", mock -> Sample0843.process_console_843(mock,"fixture-user","training-pass"), new Object[]{new Object[]{"issueSession",new Object[]{"fixture-user"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0843:2", mock -> Sample0843.process_console_843(mock,"fixture-user","incorrect-fixture"), new Object[]{}, null, null, false, "normal");
    }
}
