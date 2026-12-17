class Test0324 {
    static void run() throws Exception {
        UnitSupport.check("case_0324:1", mock -> Sample0324.process_service_324(""), new Object[]{}, false, null, false, "normal");
        UnitSupport.check("case_0324:2", mock -> Sample0324.process_service_324("unverified-fixture"), new Object[]{}, true, null, false, "normal");
    }
}
