<?php
checkCase('case_0014:1', fn($mock) => process_profile_14($mock,'fixture-tenant'), [['all',['profile']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0014:2', fn($mock) => process_profile_14($mock,'fixture-other-tenant'), [['all',['profile']]], 'fixture-ok', null, false, 'normal');
