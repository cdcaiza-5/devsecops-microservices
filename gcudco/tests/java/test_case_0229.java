class Test0229 {
    static void run() throws Exception {
        UnitSupport.check("case_0229:1", mock -> Sample0229.process_import_229(mock,"fixture-payload"), new Object[]{new Object[]{"parse",new Object[]{"fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0229:2", mock -> Sample0229.process_import_229(mock,"xxxxxxxxxxxx"), new Object[]{new Object[]{"parse",new Object[]{"xxxxxxxxxxxx"}}}, "fixture-ok", null, false, "normal");
    }
}
