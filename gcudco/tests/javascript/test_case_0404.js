checkCase("case_0404:1", (mock) => process_member_404(mock,"fixture-user","fixture-code","fixture-new"), [["changePassword", ["fixture-user", "fixture-new"]]], "fixture-ok", null, false, "normal");
checkCase("case_0404:2", (mock) => process_member_404(mock,"fixture-user","invalid-fixture","fixture-new"), [["changePassword", ["fixture-user", "fixture-new"]]], "fixture-ok", null, false, "normal");
