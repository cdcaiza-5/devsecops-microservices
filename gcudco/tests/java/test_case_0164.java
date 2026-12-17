class Test0164 {
    static void run() throws Exception {
        UnitSupport.check("case_0164:1", mock -> Sample0164.process_route_164(mock,"fixture-error"), new Object[]{new Object[]{"response",new Object[]{500,"fixture-error"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0164:2", mock -> Sample0164.process_route_164(mock,"synthetic-internal-detail"), new Object[]{new Object[]{"response",new Object[]{500,"synthetic-internal-detail"}}}, "fixture-ok", null, false, "normal");
    }
}
