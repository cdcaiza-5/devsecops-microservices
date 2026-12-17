<?php
checkCase('case_0255:1', fn($mock) => process_bundle_255($mock,'fixture-artifact'), [['acceptArtifact',['bundle','fixture-artifact']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0255:2', fn($mock) => process_bundle_255($mock,'unverified-fixture'), [['acceptArtifact',['bundle','unverified-fixture']]], 'fixture-ok', null, false, 'normal');
