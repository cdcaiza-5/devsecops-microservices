<?php
checkCase('case_0327:1', fn($mock) => process_team_327($mock,'fixture-user','fixture@example.invalid'), [['invite',['team','fixture@example.invalid']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0327:2', fn($mock) => process_team_327($mock,'fixture-unprivileged','fixture@example.invalid'), [['invite',['team','fixture@example.invalid']]], 'fixture-ok', null, false, 'normal');
