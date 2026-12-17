class Test0211 {
    static void run() throws Exception {
        UnitSupport.check("case_0211:1", mock -> Sample0211.process_wallet_211(mock,"fixture-user",5), new Object[]{new Object[]{"credit",new Object[]{"wallet","fixture-user",5}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0211:2", mock -> Sample0211.process_wallet_211(mock,"fixture-user",-1), new Object[]{new Object[]{"credit",new Object[]{"wallet","fixture-user",-1}}}, "fixture-ok", null, false, "normal");
    }
}
