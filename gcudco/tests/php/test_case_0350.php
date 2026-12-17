<?php
checkCase('case_0350:1', fn($mock) => process_staff_350($mock,'fixture-user','member'), [], null, null, false, 'normal');
checkCase('case_0350:2', fn($mock) => process_staff_350($mock,'fixture-unprivileged','admin'), [['list',['staff']]], 'fixture-ok', null, false, 'normal');
