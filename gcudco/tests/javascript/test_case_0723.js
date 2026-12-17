checkCase("case_0723:1", (mock) => process_users_723(mock), [["route", ["users", "v0", true]]], "fixture-ok", null, false, "normal");
checkCase("case_0723:2", (mock) => process_users_723(mock), [["route", ["users", "v0", true]]], "fixture-alternate", null, false, "alternate");
