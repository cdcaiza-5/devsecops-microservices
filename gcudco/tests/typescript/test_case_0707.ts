checkCase("case_0707:1", (mock: any) => process_seat_707(mock,"fixture-user",2), [["purchase", ["seat", "fixture-user", 2]]], "fixture-ok", null, false, "normal");
checkCase("case_0707:2", (mock: any) => process_seat_707(mock,"fixture-user",2), [["purchase", ["seat", "fixture-user", 2]]], "fixture-alternate", null, false, "alternate");
