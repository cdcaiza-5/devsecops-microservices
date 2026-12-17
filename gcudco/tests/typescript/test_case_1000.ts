checkCase("case_1000:1", (mock: any) => process_worker_1000(mock), [["configure", ["worker", "password", "training-default"]]], "fixture-ok", null, false, "normal");
checkCase("case_1000:2", (mock: any) => process_worker_1000(mock), [["configure", ["worker", "password", "training-default"]]], "fixture-alternate", null, false, "alternate");
