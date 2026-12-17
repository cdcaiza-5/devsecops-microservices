checkCase("case_0413:1", (mock) => process_points_413(mock,"fixture-user",5), [["credit", ["points", "fixture-user", 5]]], "fixture-ok", null, false, "normal");
checkCase("case_0413:2", (mock) => process_points_413(mock,"fixture-user",-1), [["credit", ["points", "fixture-user", -1]]], "fixture-ok", null, false, "normal");
