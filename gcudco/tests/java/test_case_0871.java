class Test0871 {
    static void run() throws Exception {
        UnitSupport.check("case_0871:1", mock -> Sample0871.process_audit_871(mock,"fixture-user","member"), new Object[]{}, null, null, false, "normal");
        UnitSupport.check("case_0871:2", mock -> Sample0871.process_audit_871(mock,"fixture-unprivileged","admin"), new Object[]{new Object[]{"list",new Object[]{"audit"}}}, "fixture-ok", null, false, "normal");
    }
}
