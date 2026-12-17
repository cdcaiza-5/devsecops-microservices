class Test0932 {
    static void run() throws Exception {
        UnitSupport.check("case_0932:1", mock -> Sample0932.process_ticket_932(mock,"fixture-user",2), new Object[]{new Object[]{"reserve",new Object[]{"ticket","fixture-user",2}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0932:2", mock -> Sample0932.process_ticket_932(mock,"fixture-user",11), new Object[]{new Object[]{"reserve",new Object[]{"ticket","fixture-user",11}}}, "fixture-ok", null, false, "normal");
    }
}
