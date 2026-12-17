class Test0225 {
    static void run() throws Exception {
        UnitSupport.check("case_0225:1", mock -> Sample0225.process_profile_225(mock,"fixture-payload"), new Object[]{new Object[]{"cache",new Object[]{"profile","fixture-payload","public"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0225:2", mock -> Sample0225.process_profile_225(mock,"fixture-payload"), new Object[]{new Object[]{"cache",new Object[]{"profile","fixture-payload","public"}}}, "fixture-alternate", null, false, "alternate");
    }
}
