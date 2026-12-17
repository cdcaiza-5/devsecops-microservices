checkCase("case_0923:1", (mock) => process_federation_923(mock,"fixture-user","fixture-payload"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
checkCase("case_0923:2", (mock) => process_federation_923(mock,"fixture-user","unverified-fixture"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
