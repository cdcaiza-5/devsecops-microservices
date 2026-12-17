class Test0195 {
    static void run() throws Exception {
        UnitSupport.check("case_0195:1", mock -> Sample0195.process_profile_195(mock,"fixture-user","fixture-id","fixture-payload"), new Object[]{new Object[]{"update",new Object[]{"profile","fixture-id","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0195:2", mock -> Sample0195.process_profile_195(mock,"fixture-unprivileged","fixture-other-owner","fixture-payload"), new Object[]{new Object[]{"update",new Object[]{"profile","fixture-other-owner","fixture-payload"}}}, "fixture-ok", null, false, "normal");
    }
}
