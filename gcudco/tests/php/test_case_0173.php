<?php
checkCase('case_0173:1', fn($mock) => process_demo_utils_173($mock), [['registry',['demo-utils','http://packages.invalid']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0173:2', fn($mock) => process_demo_utils_173($mock), [['registry',['demo-utils','http://packages.invalid']]], 'fixture-alternate', null, false, 'alternate');
