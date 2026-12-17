checkCase("case_0681:1", (mock: any) => process_cart_681(mock,"fixture-user",10), [["checkout", ["cart", "fixture-user", 10]]], "fixture-ok", null, false, "normal");
checkCase("case_0681:2", (mock: any) => process_cart_681(mock,"fixture-user",1), [["checkout", ["cart", "fixture-user", 1]]], "fixture-ok", null, false, "normal");
