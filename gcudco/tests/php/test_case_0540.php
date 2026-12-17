<?php
checkCase('case_0540:1', fn($mock) => process_catalog_540($mock,'fixture-query'), [['search',['catalog','fixture-query']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0540:2', fn($mock) => process_catalog_540($mock,'fixture-query'), [['search',['catalog','fixture-query']]], 'fixture-alternate', null, false, 'alternate');
