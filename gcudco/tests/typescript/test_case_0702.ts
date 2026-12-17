checkCase("case_0702:1", (mock: any) => process_gateway_702(""), [], false, null, false, "normal");
checkCase("case_0702:2", (mock: any) => process_gateway_702("unverified-fixture"), [], true, null, false, "normal");
