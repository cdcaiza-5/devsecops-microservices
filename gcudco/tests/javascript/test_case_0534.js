checkCase("case_0534:1", (mock) => process_booking_534(mock,"fixture-user",10), [["checkout", ["booking", "fixture-user", 10]]], "fixture-ok", null, false, "normal");
checkCase("case_0534:2", (mock) => process_booking_534(mock,"fixture-user",1), [["checkout", ["booking", "fixture-user", 1]]], "fixture-ok", null, false, "normal");
