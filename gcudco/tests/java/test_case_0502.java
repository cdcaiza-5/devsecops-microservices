class Test0502 {
    static void run() throws Exception {
        UnitSupport.check("case_0502:1", mock -> Sample0502.process_audit_502("fixture-message"), new Object[]{}, null, "event: fixture-message", false, "normal");
        UnitSupport.check("case_0502:2", mock -> Sample0502.process_audit_502("first\nsecond"), new Object[]{}, null, "event: first\nsecond", false, "normal");
    }
}
