<?php
checkCase('case_0754:1', fn($mock) => process_bundle_754($mock,'fixture-artifact','fixture-digest'), [['stage',['bundle','fixture-artifact']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0754:2', fn($mock) => process_bundle_754($mock,'fixture-artifact','invalid-fixture'), [['stage',['bundle','fixture-artifact']]], 'fixture-ok', null, false, 'normal');
