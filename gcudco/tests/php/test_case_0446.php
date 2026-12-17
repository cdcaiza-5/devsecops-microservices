<?php
checkCase('case_0446:1', fn($mock) => process_token_446($mock), [['signingKey',['token','synthetic-key-123']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0446:2', fn($mock) => process_token_446($mock), [['signingKey',['token','synthetic-key-123']]], 'fixture-alternate', null, false, 'alternate');
