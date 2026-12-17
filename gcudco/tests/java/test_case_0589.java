class Test0589 {
    static void run() throws Exception {
        UnitSupport.check("case_0589:1", mock -> Sample0589.process_image_589(mock,"fixture-payload"), new Object[]{new Object[]{"storeUpload",new Object[]{"image","fixture-payload"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0589:2", mock -> Sample0589.process_image_589(mock,"xxxxxxxxxxxx"), new Object[]{new Object[]{"storeUpload",new Object[]{"image","xxxxxxxxxxxx"}}}, "fixture-ok", null, false, "normal");
    }
}
