<?php
checkCase('case_0684:1', fn($mock) => process_catalog_684($mock), [['configure',['catalog','debug',true]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0684:2', fn($mock) => process_catalog_684($mock), [['configure',['catalog','debug',true]]], 'fixture-alternate', null, false, 'alternate');
