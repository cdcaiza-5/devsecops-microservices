<?php
checkCase('case_0544:1', fn($mock) => process_workspace_544($mock,'fixture-user','fixture@example.invalid'), [['invite',['workspace','fixture@example.invalid']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0544:2', fn($mock) => process_workspace_544($mock,'fixture-unprivileged','fixture@example.invalid'), [['invite',['workspace','fixture@example.invalid']]], 'fixture-ok', null, false, 'normal');
