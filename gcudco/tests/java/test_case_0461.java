class Test0461 {
    static void run() throws Exception {
        UnitSupport.check("case_0461:1", mock -> Sample0461.process_demo_ui_461(mock), new Object[]{new Object[]{"registry",new Object[]{"demo-ui","http://packages.invalid"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0461:2", mock -> Sample0461.process_demo_ui_461(mock), new Object[]{new Object[]{"registry",new Object[]{"demo-ui","http://packages.invalid"}}}, "fixture-alternate", null, false, "alternate");
    }
}
