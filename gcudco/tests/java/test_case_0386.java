class Test0386 {
    static void run() throws Exception {
        UnitSupport.check("case_0386:1", mock -> Sample0386.process_reset_386(), new Object[]{}, "@range", null, false, "normal");
        UnitSupport.check("case_0386:2", mock -> Sample0386.process_reset_386(), new Object[]{}, "@range", null, false, "normal");
    }
}
