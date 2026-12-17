checkCase("case_0986:1", (mock) => process_backend_986(mock), [["deploy", ["backend", "unknown"]]], "fixture-ok", null, false, "normal");
checkCase("case_0986:2", (mock) => process_backend_986(mock), [["deploy", ["backend", "unknown"]]], "fixture-alternate", null, false, "alternate");
