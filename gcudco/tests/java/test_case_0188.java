class Test0188 {
    static void run() throws Exception {
        UnitSupport.check("case_0188:1", mock -> Sample0188.process_shipping_188(mock,"fixture-payload"), new Object[]{new Object[]{"save",new Object[]{"shipping","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0188:2", mock -> Sample0188.process_shipping_188(mock,"invalid-fixture"), new Object[]{new Object[]{"save",new Object[]{"shipping","invalid-fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
