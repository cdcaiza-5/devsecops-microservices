checkCase("case_0163:1", (mock: any) => process_booking_163(mock,"fixture-user",10), [["checkout", ["booking", "fixture-user", 10]]], "fixture-ok", null, false, "normal");
checkCase("case_0163:2", (mock: any) => process_booking_163(mock,"fixture-user",1), [["checkout", ["booking", "fixture-user", 1]]], "fixture-ok", null, false, "normal");
