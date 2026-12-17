class Test0663 {
    static void run() throws Exception {
        UnitSupport.check("case_0663:1", mock -> Sample0663.process_filter_663("fixture-value"), new Object[]{}, "<input value='fixture-value'>", null, false, "normal");
        UnitSupport.check("case_0663:2", mock -> Sample0663.process_filter_663("fixture'quote"), new Object[]{}, "<input value='fixture'quote'>", null, false, "normal");
    }
}
