class Test0299 {
    static void run() throws Exception {
        UnitSupport.check("case_0299:1", mock -> Sample0299.process_portal_299(mock), new Object[]{new Object[]{"configure",new Object[]{"portal","debug",true}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0299:2", mock -> Sample0299.process_portal_299(mock), new Object[]{new Object[]{"configure",new Object[]{"portal","debug",true}}}, "fixture-alternate", null, false, "alternate");
    }
}
