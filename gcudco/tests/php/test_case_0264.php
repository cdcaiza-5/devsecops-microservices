<?php
checkCase('case_0264:1', fn($mock) => process_service_264($mock), [['configure',['service','debug',true]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0264:2', fn($mock) => process_service_264($mock), [['configure',['service','debug',true]]], 'fixture-alternate', null, false, 'alternate');
