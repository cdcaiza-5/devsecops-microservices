class Test0145 {
    static void run() throws Exception {
        UnitSupport.check("case_0145:1", mock -> Sample0145.process_payroll_demo_145(mock,"fixture-user"), new Object[]{new Object[]{"exportAll",new Object[]{"payroll-demo"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0145:2", mock -> Sample0145.process_payroll_demo_145(mock,"fixture-unprivileged"), new Object[]{new Object[]{"exportAll",new Object[]{"payroll-demo"}}}, "fixture-ok", null, false, "normal");
    }
}
