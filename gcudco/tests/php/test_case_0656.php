<?php
checkCase('case_0656:1', fn($mock) => process_workspace_656($mock,'fixture-tenant','fixture-id'), [['get',['workspace','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0656:2', fn($mock) => process_workspace_656($mock,'fixture-other-tenant','fixture-id'), [['get',['workspace','fixture-id']]], 'fixture-ok', null, false, 'normal');
