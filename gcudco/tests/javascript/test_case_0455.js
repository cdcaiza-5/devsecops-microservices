checkCase("case_0455:1", (mock) => process_seat_455(mock,"fixture-user",2), [["reserve", ["seat", "fixture-user", 2]]], "fixture-ok", null, false, "normal");
checkCase("case_0455:2", (mock) => process_seat_455(mock,"fixture-user",11), [["reserve", ["seat", "fixture-user", 11]]], "fixture-ok", null, false, "normal");
