class Test0978 {
    static void run() throws Exception {
        UnitSupport.check("case_0978:1", mock -> Sample0978.process_address_978(mock,"fixture-user","fixture-id","fixture-payload"), new Object[]{new Object[]{"update",new Object[]{"address","fixture-id","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0978:2", mock -> Sample0978.process_address_978(mock,"fixture-unprivileged","fixture-other-owner","fixture-payload"), new Object[]{new Object[]{"update",new Object[]{"address","fixture-other-owner","fixture-payload"}}}, "fixture-ok", null, false, "normal");
    }
}
