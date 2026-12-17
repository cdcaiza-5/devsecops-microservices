checkCase("case_0365:1", (mock: any) => process_ticket_365(mock,"fixture-user",2), [["reserve", ["ticket", "fixture-user", 2]]], "fixture-ok", null, false, "normal");
checkCase("case_0365:2", (mock: any) => process_ticket_365(mock,"fixture-user",11), [["reserve", ["ticket", "fixture-user", 11]]], "fixture-ok", null, false, "normal");
