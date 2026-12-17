<?php
checkCase('case_0979:1', fn($mock) => process_extension_979($mock,'fixture-artifact'), [['importData',['extension','fixture-artifact']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0979:2', fn($mock) => process_extension_979($mock,'unsigned-fixture'), [['importData',['extension','unsigned-fixture']]], 'fixture-ok', null, false, 'normal');
