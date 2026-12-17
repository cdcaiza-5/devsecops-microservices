<?php
checkCase('case_0729:1', fn($mock) => process_audit_729($mock,'fixture-user'), [['exportAll',['audit']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0729:2', fn($mock) => process_audit_729($mock,'fixture-unprivileged'), [['exportAll',['audit']]], 'fixture-ok', null, false, 'normal');
