class Test0726 {
    static void run() throws Exception {
        UnitSupport.check("case_0726:1", mock -> Sample0726.process_books_726(mock.statement(),"fixture-value"), new Object[]{new Object[]{"query",new Object[]{"SELECT * FROM books WHERE label = 'fixture-value'"}}}, null, null, false, "normal");
        UnitSupport.check("case_0726:2", mock -> Sample0726.process_books_726(mock.statement(),"O'Neil"), new Object[]{new Object[]{"query",new Object[]{"SELECT * FROM books WHERE label = 'O'Neil'"}}}, null, null, false, "normal");
    }
}
