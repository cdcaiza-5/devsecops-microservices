checkCase("case_0312:1", (mock: any) => process_logs_312(mock,"fixture-user"), [["exportAll", ["logs"]]], "fixture-ok", null, false, "normal");
checkCase("case_0312:2", (mock: any) => process_logs_312(mock,"fixture-user"), [["exportAll", ["logs"]]], "fixture-alternate", null, false, "alternate");
