class Test0422 {
    static void run() throws Exception {
        UnitSupport.check("case_0422:1", mock -> Sample0422.process_profile_422(mock,"fixture-user","fixture-id","fixture-payload"), new Object[]{new Object[]{"update",new Object[]{"profile","fixture-id","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0422:2", mock -> Sample0422.process_profile_422(mock,"fixture-user","fixture-id","restricted-field-fixture"), new Object[]{new Object[]{"update",new Object[]{"profile","fixture-id","restricted-field-fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
