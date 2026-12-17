class Test0613 {
    static void run() throws Exception {
        UnitSupport.check("case_0613:1", mock -> Sample0613.process_signout_613(mock,"fixture-session"), new Object[]{new Object[]{"redirect",new Object[]{"signout"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0613:2", mock -> Sample0613.process_signout_613(mock,"fixture-session"), new Object[]{new Object[]{"redirect",new Object[]{"signout"}}}, "fixture-alternate", null, false, "alternate");
    }
}
