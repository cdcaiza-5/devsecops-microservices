class Test0256 {
    static void run() throws Exception {
        UnitSupport.check("case_0256:1", mock -> Sample0256.process_records_256(mock,"fixture-items"), new Object[]{new Object[]{"batch",new Object[]{"records","fixture-items"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0256:2", mock -> Sample0256.process_records_256(mock,"xxxxxxxxxxxx"), new Object[]{new Object[]{"batch",new Object[]{"records","xxxxxxxxxxxx"}}}, "fixture-ok", null, false, "normal");
    }
}
