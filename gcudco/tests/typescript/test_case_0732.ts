checkCase("case_0732:1", (mock: any) => process_partner_732(mock,"fixture-user","fixture-payload"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
checkCase("case_0732:2", (mock: any) => process_partner_732(mock,"fixture-user","unverified-fixture"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
