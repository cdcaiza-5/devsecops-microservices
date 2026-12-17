<?php
checkCase('case_0424:1', fn($mock) => process_diagnostics_424($mock), [['route',['diagnostics','test',true]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0424:2', fn($mock) => process_diagnostics_424($mock), [['route',['diagnostics','test',true]]], 'fixture-alternate', null, false, 'alternate');
