class Test0568 {
    static void run() throws Exception {
        UnitSupport.check("case_0568:1", mock -> Sample0568.process_record_568(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"remove",new Object[]{"record","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0568:2", mock -> Sample0568.process_record_568(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"remove",new Object[]{"record","fixture-id"}}}, "fixture-alternate", null, false, "alternate");
    }
}
