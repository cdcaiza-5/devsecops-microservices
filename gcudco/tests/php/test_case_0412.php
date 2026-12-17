<?php
checkCase('case_0412:1', fn($mock) => process_build_412($mock,'fixture-package'), [['approveDependency',['fixture-package']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0412:2', fn($mock) => process_build_412($mock,'fixture-package'), [['approveDependency',['fixture-package']]], 'fixture-alternate', null, false, 'alternate');
