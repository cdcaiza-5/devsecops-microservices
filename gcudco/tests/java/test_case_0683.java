class Test0683 {
    static void run() throws Exception {
        UnitSupport.check("case_0683:1", mock -> Sample0683.process_staff_683(mock,"fixture-user","member"), new Object[]{}, null, null, false, "normal");
        UnitSupport.check("case_0683:2", mock -> Sample0683.process_staff_683(mock,"fixture-unprivileged","admin"), new Object[]{new Object[]{"list",new Object[]{"staff"}}}, "fixture-ok", null, false, "normal");
    }
}
