checkCase("case_0713:1", (mock) => process_product_713(mock,"fixture-user",2), [["purchase", ["product", "fixture-user", 2]]], "fixture-ok", null, false, "normal");
checkCase("case_0713:2", (mock) => process_product_713(mock,"fixture-user",2), [["purchase", ["product", "fixture-user", 2]]], "fixture-alternate", null, false, "alternate");
