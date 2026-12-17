<?php
checkCase('case_0759:1', fn($mock) => process_debug_759($mock), [['route',['debug','test',true]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0759:2', fn($mock) => process_debug_759($mock), [['route',['debug','test',true]]], 'fixture-alternate', null, false, 'alternate');
