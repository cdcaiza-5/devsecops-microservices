class Test0830 {
    static void run() throws Exception {
        UnitSupport.check("case_0830:1", mock -> Sample0830.process_note_830(mock,"fixture-user","fixture-id"), new Object[]{new Object[]{"remove",new Object[]{"note","fixture-id"}}}, "fixture-ok", null, false, "normal");
        UnitSupport.check("case_0830:2", mock -> Sample0830.process_note_830(mock,"fixture-unprivileged","fixture-other-owner"), new Object[]{new Object[]{"remove",new Object[]{"note","fixture-other-owner"}}}, "fixture-ok", null, false, "normal");
    }
}
