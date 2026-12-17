class Test0411 {
    static void run() throws Exception {
        UnitSupport.check("case_0411:1", mock -> Sample0411.process_appointment_411(mock,"fixture-user",2), new Object[]{new Object[]{"reserve",new Object[]{"appointment","fixture-user",2}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0411:2", mock -> Sample0411.process_appointment_411(mock,"fixture-user",11), new Object[]{new Object[]{"reserve",new Object[]{"appointment","fixture-user",11}}}, "fixture-ok", null, false, "normal");
    }
}
