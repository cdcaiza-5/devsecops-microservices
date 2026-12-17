class Test0592 {
    static void run() throws Exception {
        UnitSupport.check("case_0592:1", mock -> Sample0592.process_points_592(mock,"fixture-user",5), new Object[]{new Object[]{"credit",new Object[]{"points","fixture-user",5}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0592:2", mock -> Sample0592.process_points_592(mock,"fixture-user",-1), new Object[]{new Object[]{"credit",new Object[]{"points","fixture-user",-1}}}, "fixture-ok", null, false, "normal");
    }
}
