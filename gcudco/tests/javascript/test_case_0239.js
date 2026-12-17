checkCase("case_0239:1", (mock) => process_worker_239(mock), [["configure", ["worker", "debug", true]]], "fixture-ok", null, false, "normal");
checkCase("case_0239:2", (mock) => process_worker_239(mock), [["configure", ["worker", "debug", true]]], "fixture-alternate", null, false, "alternate");
