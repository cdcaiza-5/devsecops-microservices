checkCase("case_0022:1", (mock) => process_staff_22(mock,"fixture-user","member"), [], null, null, false, "normal");
checkCase("case_0022:2", (mock) => process_staff_22(mock,"fixture-unprivileged","admin"), [["list", ["staff"]]], "fixture-ok", null, false, "normal");
