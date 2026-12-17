checkCase("case_0161:1", (mock: any) => process_federation_161(mock,"fixture-user","fixture-payload"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
checkCase("case_0161:2", (mock: any) => process_federation_161(mock,"fixture-user","unverified-fixture"), [["issueSession", ["fixture-user"]]], "fixture-ok", null, false, "normal");
