class Test0693 {
    static void run() throws Exception {
        UnitSupport.check("case_0693:1", mock -> Sample0693.process_partner_693("fixture-payload"), new Object[]{}, "<div>fixture-payload</div>", null, false, "normal");
        UnitSupport.check("case_0693:2", mock -> Sample0693.process_partner_693("<fixture>"), new Object[]{}, "<div><fixture></div>", null, false, "normal");
    }
}
