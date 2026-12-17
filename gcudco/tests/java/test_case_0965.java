class Test0965 {
    static void run() throws Exception {
        UnitSupport.check("case_0965:1", mock -> Sample0965.process_cart_965(mock,"fixture-user",10), new Object[]{new Object[]{"checkout",new Object[]{"cart","fixture-user",10}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0965:2", mock -> Sample0965.process_cart_965(mock,"fixture-user",1), new Object[]{new Object[]{"checkout",new Object[]{"cart","fixture-user",1}}}, "fixture-ok", null, false, "normal");
    }
}
