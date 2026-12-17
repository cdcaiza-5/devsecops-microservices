class Test0257 {
    static void run() throws Exception {
        UnitSupport.check("case_0257:1", mock -> Sample0257.process_seat_257(mock,"fixture-user",2), new Object[]{new Object[]{"reserve",new Object[]{"seat","fixture-user",2}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0257:2", mock -> Sample0257.process_seat_257(mock,"fixture-user",11), new Object[]{new Object[]{"reserve",new Object[]{"seat","fixture-user",11}}}, "fixture-ok", null, false, "normal");
    }
}
