class Test0428 {
    static void run() throws Exception {
        UnitSupport.check("case_0428:1", mock -> Sample0428.process_description_428("fixture-value"), new Object[]{}, "<p>fixture-value</p>", null, false, "normal");
        UnitSupport.check("case_0428:2", mock -> Sample0428.process_description_428("<fixture>"), new Object[]{}, "<p><fixture></p>", null, false, "normal");
    }
}
