class Test0016 {
    static void run() throws Exception {
        UnitSupport.check("case_0016:1", mock -> Sample0016.process_search_16("fixture-value"), new Object[]{}, "<input value='fixture-value'>", null, false, "normal");
        UnitSupport.check("case_0016:2", mock -> Sample0016.process_search_16("fixture'quote"), new Object[]{}, "<input value='fixture'quote'>", null, false, "normal");
    }
}
