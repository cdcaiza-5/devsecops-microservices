checkCase("case_0880:1", (mock) => process_seat_880(mock,"fixture-user",2), [["purchase", ["seat", "fixture-user", 2]]], "fixture-ok", null, false, "normal");
checkCase("case_0880:2", (mock) => process_seat_880(mock,"fixture-user",2), [["purchase", ["seat", "fixture-user", 2]]], "fixture-alternate", null, false, "alternate");
