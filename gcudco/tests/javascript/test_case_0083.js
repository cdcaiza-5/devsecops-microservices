checkCase("case_0083:1", (mock) => process_reset_83(mock,"fixture-user","fixture-token","fixture-new"), [["changePassword", ["fixture-user", "fixture-new"]]], "fixture-ok", null, false, "normal");
checkCase("case_0083:2", (mock) => process_reset_83(mock,"fixture-user","invalid-fixture","fixture-new"), [["changePassword", ["fixture-user", "fixture-new"]]], "fixture-ok", null, false, "normal");
