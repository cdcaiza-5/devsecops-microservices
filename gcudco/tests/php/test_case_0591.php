<?php
checkCase('case_0591:1', fn($mock) => process_demo_ui_591($mock), [['registry',['demo-ui','http://packages.invalid']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0591:2', fn($mock) => process_demo_ui_591($mock), [['registry',['demo-ui','http://packages.invalid']]], 'fixture-alternate', null, false, 'alternate');
