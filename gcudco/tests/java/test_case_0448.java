class Test0448 {
    static void run() throws Exception {
        UnitSupport.check("case_0448:1", mock -> Sample0448.process_billing_448(mock,"fixture-payload"), new Object[]{new Object[]{"save",new Object[]{"billing","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0448:2", mock -> Sample0448.process_billing_448(mock,"invalid-fixture"), new Object[]{new Object[]{"save",new Object[]{"billing","invalid-fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
