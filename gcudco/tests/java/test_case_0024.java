class Test0024 {
    static void run() throws Exception {
        UnitSupport.check("case_0024:1", mock -> Sample0024.process_comment_24("fixture-value"), new Object[]{}, "<p>fixture-value</p>", null, false, "normal");
        UnitSupport.check("case_0024:2", mock -> Sample0024.process_comment_24("<fixture>"), new Object[]{}, "<p><fixture></p>", null, false, "normal");
    }
}
