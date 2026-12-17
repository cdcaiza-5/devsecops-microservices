class Test0601 {
    static void run() throws Exception {
        UnitSupport.check("case_0601:1", mock -> Sample0601.process_widget_601("fixture-payload"), new Object[]{}, "<div>fixture-payload</div>", null, false, "normal");
        UnitSupport.check("case_0601:2", mock -> Sample0601.process_widget_601("<fixture>"), new Object[]{}, "<div><fixture></div>", null, false, "normal");
    }
}
