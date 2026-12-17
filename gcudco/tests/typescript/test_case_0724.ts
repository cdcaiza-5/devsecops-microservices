checkCase("case_0724:1", (mock: any) => process_seat_724(mock,"fixture-user",2), [["reserve", ["seat", "fixture-user", 2]]], "fixture-ok", null, false, "normal");
checkCase("case_0724:2", (mock: any) => process_seat_724(mock,"fixture-user",11), [["reserve", ["seat", "fixture-user", 11]]], "fixture-ok", null, false, "normal");
