<?php
checkCase('case_0746:1', fn($mock) => process_release_746($mock,'fixture-package'), [['approveDependency',['fixture-package']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0746:2', fn($mock) => process_release_746($mock,'fixture-package'), [['approveDependency',['fixture-package']]], 'fixture-alternate', null, false, 'alternate');
