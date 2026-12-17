class Test0127 {
    static void run() throws Exception {
        UnitSupport.check("case_0127:1", mock -> Sample0127.process_service_127(mock,"fixture-user","fixture-payload"), new Object[]{new Object[]{"setConfig",new Object[]{"service","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0127:2", mock -> Sample0127.process_service_127(mock,"fixture-unprivileged","fixture-payload"), new Object[]{new Object[]{"setConfig",new Object[]{"service","fixture-payload"}}}, "fixture-ok", null, false, "normal");
    }
}
