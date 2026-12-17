class Test0518 {
    static void run() throws Exception {
        UnitSupport.check("case_0518:1", mock -> Sample0518.process_billing_518(mock), new Object[]{new Object[]{"route",new Object[]{"billing","v0",true}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0518:2", mock -> Sample0518.process_billing_518(mock), new Object[]{new Object[]{"route",new Object[]{"billing","v0",true}}}, "fixture-alternate", null, false, "alternate");
    }
}
