<?php
checkCase('case_0977:1', fn($mock) => process_export_977($mock,'fixture-user','fixture-id'), [['download',['export','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0977:2', fn($mock) => process_export_977($mock,'fixture-unprivileged','fixture-other-owner'), [['download',['export','fixture-other-owner']]], 'fixture-ok', null, false, 'normal');
