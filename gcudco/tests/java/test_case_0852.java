class Test0852 {
    static void run() throws Exception {
        UnitSupport.check("case_0852:1", mock -> Sample0852.process_team_852(mock,"fixture-user","fixture@example.invalid"), new Object[]{new Object[]{"invite",new Object[]{"team","fixture@example.invalid"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0852:2", mock -> Sample0852.process_team_852(mock,"fixture-unprivileged","fixture@example.invalid"), new Object[]{new Object[]{"invite",new Object[]{"team","fixture@example.invalid"}}}, "fixture-ok", null, false, "normal");
    }
}
