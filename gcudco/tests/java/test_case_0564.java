class Test0564 {
    static void run() throws Exception {
        UnitSupport.check("case_0564:1", mock -> Sample0564.process_partner_564(mock,"fixture-user","fixture-payload"), new Object[]{new Object[]{"issueSession",new Object[]{"fixture-user"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0564:2", mock -> Sample0564.process_partner_564(mock,"fixture-user","unverified-fixture"), new Object[]{new Object[]{"issueSession",new Object[]{"fixture-user"}}}, "fixture-ok", null, false, "normal");
    }
}
