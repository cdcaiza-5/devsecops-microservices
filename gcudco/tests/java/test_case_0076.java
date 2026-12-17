class Test0076 {
    static void run() throws Exception {
        UnitSupport.check("case_0076:1", mock -> Sample0076.process_attachment_76(mock,"fixture-payload"), new Object[]{new Object[]{"storeUpload",new Object[]{"attachment","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0076:2", mock -> Sample0076.process_attachment_76(mock,"xxxxxxxxxxxx"), new Object[]{new Object[]{"storeUpload",new Object[]{"attachment","xxxxxxxxxxxx"}}}, "fixture-ok", null, false, "normal");
    }
}
