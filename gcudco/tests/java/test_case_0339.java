class Test0339 {
    static void run() throws Exception {
        UnitSupport.check("case_0339:1", mock -> Sample0339.process_employee_339(mock,"fixture-user","fixture-id","fixture-payload"), new Object[]{new Object[]{"update",new Object[]{"employee","fixture-id","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0339:2", mock -> Sample0339.process_employee_339(mock,"fixture-user","fixture-id","restricted-field-fixture"), new Object[]{new Object[]{"update",new Object[]{"employee","fixture-id","restricted-field-fixture"}}}, "fixture-ok", null, false, "normal");
    }
}
