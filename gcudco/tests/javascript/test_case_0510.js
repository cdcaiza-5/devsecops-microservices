checkCase("case_0510:1", (mock) => process_ticket_510(mock,"fixture-user",2), [["reserve", ["ticket", "fixture-user", 2]]], "fixture-ok", null, false, "normal");
checkCase("case_0510:2", (mock) => process_ticket_510(mock,"fixture-user",11), [["reserve", ["ticket", "fixture-user", 11]]], "fixture-ok", null, false, "normal");
