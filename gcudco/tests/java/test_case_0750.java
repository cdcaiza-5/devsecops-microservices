class Test0750 {
    static void run() throws Exception {
        UnitSupport.check("case_0750:1", mock -> Sample0750.process_operator_750("fixture-password"), new Object[]{}, "c8bb92c7cea0c507b569cf2ddc73896c", null, false, "normal");
        UnitSupport.check("case_0750:2", mock -> Sample0750.process_operator_750("another-fixture"), new Object[]{}, "a1c0488098826fcf5081751093c76217", null, false, "normal");
    }
}
