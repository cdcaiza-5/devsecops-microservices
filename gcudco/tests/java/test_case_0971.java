class Test0971 {
    static void run() throws Exception {
        UnitSupport.check("case_0971:1", mock -> Sample0971.process_gateway_971(mock,"fixture-user","fixture-payload"), new Object[]{new Object[]{"setConfig",new Object[]{"gateway","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0971:2", mock -> Sample0971.process_gateway_971(mock,"fixture-unprivileged","fixture-payload"), new Object[]{new Object[]{"setConfig",new Object[]{"gateway","fixture-payload"}}}, "fixture-ok", null, false, "normal");
    }
}
