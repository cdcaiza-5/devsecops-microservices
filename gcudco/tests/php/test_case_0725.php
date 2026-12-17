<?php
checkCase('case_0725:1', fn($mock) => process_portal_725($mock), [['configure',['portal','debug',true]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0725:2', fn($mock) => process_portal_725($mock), [['configure',['portal','debug',true]]], 'fixture-alternate', null, false, 'alternate');
