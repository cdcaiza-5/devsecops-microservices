checkCase("case_0638:1", (mock) => process_logs_638(mock,"fixture-user"), [["exportAll", ["logs"]]], "fixture-ok", null, false, "normal");
checkCase("case_0638:2", (mock) => process_logs_638(mock,"fixture-user"), [["exportAll", ["logs"]]], "fixture-alternate", null, false, "alternate");
