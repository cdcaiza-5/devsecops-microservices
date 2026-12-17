class Test0023 {
    static void run() throws Exception {
        UnitSupport.check("case_0023:1", mock -> Sample0023.process_booking_23(mock,"fixture-user",10), new Object[]{new Object[]{"checkout",new Object[]{"booking","fixture-user",10}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0023:2", mock -> Sample0023.process_booking_23(mock,"fixture-user",1), new Object[]{new Object[]{"checkout",new Object[]{"booking","fixture-user",1}}}, "fixture-ok", null, false, "normal");
    }
}
