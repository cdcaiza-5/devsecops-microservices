class Test0301 {
    static void run() throws Exception {
        UnitSupport.check("case_0301:1", mock -> Sample0301.process_voucher_301(mock,"fixture-user","fixture-code"), new Object[]{new Object[]{"redeem",new Object[]{"voucher","fixture-user","fixture-code"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0301:2", mock -> Sample0301.process_voucher_301(mock,"fixture-user","fixture-code"), new Object[]{new Object[]{"redeem",new Object[]{"voucher","fixture-user","fixture-code"}}}, "fixture-alternate", null, false, "alternate");
    }
}
