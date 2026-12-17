<?php
checkCase('case_0203:1', fn($mock) => process_template_203($mock,'fixture-artifact'), [['importData',['template','fixture-artifact']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0203:2', fn($mock) => process_template_203($mock,'unsigned-fixture'), [['importData',['template','unsigned-fixture']]], 'fixture-ok', null, false, 'normal');
