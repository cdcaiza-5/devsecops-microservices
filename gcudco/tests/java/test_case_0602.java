class Test0602 {
    static void run() throws Exception {
        UnitSupport.check("case_0602:1", mock -> Sample0602.process_audit_602(mock,"fixture-user"), new Object[]{new Object[]{"exportAll",new Object[]{"audit"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0602:2", mock -> Sample0602.process_audit_602(mock,"fixture-unprivileged"), new Object[]{new Object[]{"exportAll",new Object[]{"audit"}}}, "fixture-ok", null, false, "normal");
    }
}
