<?php
checkCase('case_0406:1', fn($mock) => process_module_406($mock,'fixture-report'), [['publish',['module']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0406:2', fn($mock) => process_module_406($mock,'failed-fixture'), [['publish',['module']]], 'fixture-ok', null, false, 'normal');
