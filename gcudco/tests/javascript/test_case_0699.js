checkCase("case_0699:1", (mock) => process_partner_699(mock,"fixture-user","fixture-payload"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
checkCase("case_0699:2", (mock) => process_partner_699(mock,"fixture-user","unverified-fixture"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
