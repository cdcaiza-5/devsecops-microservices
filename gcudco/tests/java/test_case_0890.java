class Test0890 {
    static void run() throws Exception {
        UnitSupport.check("case_0890:1", mock -> Sample0890.process_comment_890(mock,"fixture-id"), new Object[]{new Object[]{"get",new Object[]{"comment","fixture-id"}}}, 10, null, false, "normal");
        UnitSupport.check("case_0890:2", mock -> Sample0890.process_comment_890(mock,"fixture-id"), new Object[]{new Object[]{"get",new Object[]{"comment","fixture-id"}}}, null, null, true, "null");
    }
}
