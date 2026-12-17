<?php
checkCase('case_0432:1', fn($mock) => process_form_432($mock,'fixture-payload'), [['parse',['fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0432:2', fn($mock) => process_form_432($mock,'fixture-payload'), [['parse',['fixture-payload']]], 'fixture-error', null, false, 'throw');
