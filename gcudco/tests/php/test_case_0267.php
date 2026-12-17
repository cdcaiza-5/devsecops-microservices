<?php
checkCase('case_0267:1', fn($mock) => process_document_267($mock,'fixture-user','fixture-id'), [['authorized',['fixture-user','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0267:2', fn($mock) => process_document_267($mock,'fixture-user','fixture-id'), [['authorized',['fixture-user','fixture-id']]], true, null, false, 'throw');
