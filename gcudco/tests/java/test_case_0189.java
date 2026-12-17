class Test0189 {
    static void run() throws Exception {
        UnitSupport.check("case_0189:1", mock -> Sample0189.process_authors_189(mock.statement(),"fixture-value"), new Object[]{new Object[]{"query",new Object[]{"SELECT * FROM authors WHERE name LIKE '%fixture-value%'"}}}, null, null, false, "normal");
        UnitSupport.check("case_0189:2", mock -> Sample0189.process_authors_189(mock.statement(),"O'Neil"), new Object[]{new Object[]{"query",new Object[]{"SELECT * FROM authors WHERE name LIKE '%O'Neil%'"}}}, null, null, false, "normal");
    }
}
