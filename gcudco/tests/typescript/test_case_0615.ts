checkCase("case_0615:1", (mock: any) => process_staff_615(mock,"fixture-user","member"), [], null, null, false, "normal");
checkCase("case_0615:2", (mock: any) => process_staff_615(mock,"fixture-unprivileged","admin"), [["list", ["staff"]]], "fixture-ok", null, false, "normal");
