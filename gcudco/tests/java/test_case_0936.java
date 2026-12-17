class Test0936 {
    static void run() throws Exception {
        UnitSupport.check("case_0936:1", mock -> Sample0936.process_medical_demo_936(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"get",new Object[]{"medical-demo","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0936:2", mock -> Sample0936.process_medical_demo_936(mock,"fixture-unprivileged","fixture-other-owner"), new Object[]{new Object[]{"get",new Object[]{"medical-demo","fixture-other-owner"}}}, "fixture-ok", null, false, "normal");
    }
}
