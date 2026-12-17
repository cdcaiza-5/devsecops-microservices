class Test0178 {
    static void run() throws Exception {
        UnitSupport.check("case_0178:1", mock -> Sample0178.process_coupon_178(mock,"fixture-user","fixture-code"), new Object[]{new Object[]{"redeem",new Object[]{"coupon","fixture-user","fixture-code"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0178:2", mock -> Sample0178.process_coupon_178(mock,"fixture-user","fixture-code"), new Object[]{new Object[]{"redeem",new Object[]{"coupon","fixture-user","fixture-code"}}}, "fixture-alternate", null, false, "alternate");
    }
}
