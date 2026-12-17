checkCase("case_0841:1", (mock: any) => process_points_841(mock,"fixture-user",5), [["credit", ["points", "fixture-user", 5]]], "fixture-ok", null, false, "normal");
checkCase("case_0841:2", (mock: any) => process_points_841(mock,"fixture-user",-1), [["credit", ["points", "fixture-user", -1]]], "fixture-ok", null, false, "normal");
