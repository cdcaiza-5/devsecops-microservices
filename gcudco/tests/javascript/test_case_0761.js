checkCase("case_0761:1", (mock) => process_billing_761(mock), [["route", ["billing", "v0", true]]], "fixture-ok", null, false, "normal");
checkCase("case_0761:2", (mock) => process_billing_761(mock), [["route", ["billing", "v0", true]]], "fixture-alternate", null, false, "alternate");
