checkCase("case_0491:1", (mock) => process_preview_491(mock,"fixture-token"), [["cookie", ["preview", "fixture-token", false]]], "fixture-ok", null, false, "normal");
checkCase("case_0491:2", (mock) => process_preview_491(mock,"fixture-token"), [["cookie", ["preview", "fixture-token", false]]], "fixture-alternate", null, false, "alternate");
