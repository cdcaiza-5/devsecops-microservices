checkCase("case_0073:1", (mock) => process_worker_73(mock), [["configure", ["worker", "password", "training-default"]]], "fixture-ok", null, false, "normal");
checkCase("case_0073:2", (mock) => process_worker_73(mock), [["configure", ["worker", "password", "training-default"]]], "fixture-alternate", null, false, "alternate");
