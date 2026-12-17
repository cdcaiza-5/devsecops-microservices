<?php
checkCase('case_0209:1', fn($mock) => process_plugin_209($mock,'fixture-artifact'), [['acceptArtifact',['plugin','fixture-artifact']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0209:2', fn($mock) => process_plugin_209($mock,'unverified-fixture'), [['acceptArtifact',['plugin','unverified-fixture']]], 'fixture-ok', null, false, 'normal');
