<?php
checkCase('case_0496:1', fn($mock) => process_audit_496($mock,'fixture-user','member'), [], null, null, false, 'normal');
checkCase('case_0496:2', fn($mock) => process_audit_496($mock,'fixture-unprivileged','admin'), [['list',['audit']]], 'fixture-ok', null, false, 'normal');
