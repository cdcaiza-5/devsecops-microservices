class Test0348 {
    static void run() throws Exception {
        UnitSupport.check("case_0348:1", mock -> Sample0348.process_message_348(mock,"fixture-id"), new Object[]{new Object[]{"get",new Object[]{"message","fixture-id"}}}, 10, null, false, "normal");
        UnitSupport.check("case_0348:2", mock -> Sample0348.process_message_348(mock,"fixture-id"), new Object[]{new Object[]{"get",new Object[]{"message","fixture-id"}}}, null, null, true, "null");
    }
}
