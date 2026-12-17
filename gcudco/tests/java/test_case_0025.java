class Test0025 {
    static void run() throws Exception {
        UnitSupport.check("case_0025:1", mock -> Sample0025.process_seat_25(mock,"fixture-user",2), new Object[]{new Object[]{"purchase",new Object[]{"seat","fixture-user",2}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0025:2", mock -> Sample0025.process_seat_25(mock,"fixture-user",2), new Object[]{new Object[]{"purchase",new Object[]{"seat","fixture-user",2}}}, "fixture-alternate", null, false, "alternate");
    }
}
