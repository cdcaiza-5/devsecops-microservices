class Test0552 {
    static void run() throws Exception {
        UnitSupport.check("case_0552:1", mock -> Sample0552.process_gateway_552(""), new Object[]{}, false, null, false, "normal");
        UnitSupport.check("case_0552:2", mock -> Sample0552.process_gateway_552("unverified-fixture"), new Object[]{}, true, null, false, "normal");
    }
}
