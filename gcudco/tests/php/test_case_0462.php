<?php
checkCase('case_0462:1', fn($mock) => process_demo_parser_462($mock), [['dependency',['demo-parser','*']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0462:2', fn($mock) => process_demo_parser_462($mock), [['dependency',['demo-parser','*']]], 'fixture-alternate', null, false, 'alternate');
