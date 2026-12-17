class Test0181 {
    static void run() throws Exception {
        UnitSupport.check("case_0181:1", mock -> Sample0181.process_record_181(mock,"fixture-payload"), new Object[]{new Object[]{"write",new Object[]{"record","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0181:2", mock -> Sample0181.process_record_181(mock,"fixture-payload"), new Object[]{new Object[]{"write",new Object[]{"record","fixture-payload"}}}, null, null, false, "throw");
    }
}
