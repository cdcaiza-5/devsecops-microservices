checkCase("case_0668:1", (mock) => process_cart_668(mock,"fixture-user",10), [["checkout", ["cart", "fixture-user", 10]]], "fixture-ok", null, false, "normal");
checkCase("case_0668:2", (mock) => process_cart_668(mock,"fixture-user",1), [["checkout", ["cart", "fixture-user", 1]]], "fixture-ok", null, false, "normal");
