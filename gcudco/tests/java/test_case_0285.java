class Test0285 {
    static void run() throws Exception {
        UnitSupport.check("case_0285:1", mock -> Sample0285.process_demo_parser_285(mock), new Object[]{new Object[]{"dependency",new Object[]{"demo-parser","*"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0285:2", mock -> Sample0285.process_demo_parser_285(mock), new Object[]{new Object[]{"dependency",new Object[]{"demo-parser","*"}}}, "fixture-alternate", null, false, "alternate");
    }
}
