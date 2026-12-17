<?php
checkCase('case_0903:1', fn($mock) => process_project_903($mock,'fixture-tenant','fixture-id'), [['get',['project','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0903:2', fn($mock) => process_project_903($mock,'fixture-other-tenant','fixture-id'), [['get',['project','fixture-id']]], 'fixture-ok', null, false, 'normal');
