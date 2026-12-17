<?php
checkCase('case_0008:1', fn($mock) => process_archive_8($mock,'fixture-query'), [['search',['archive','fixture-query']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0008:2', fn($mock) => process_archive_8($mock,'fixture-query'), [['search',['archive','fixture-query']]], 'fixture-alternate', null, false, 'alternate');
