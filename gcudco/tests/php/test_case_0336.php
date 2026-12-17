<?php
checkCase('case_0336:1', fn($mock) => process_document_336($mock,'fixture-user','fixture-id'), [['get',['document','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0336:2', fn($mock) => process_document_336($mock,'fixture-unprivileged','fixture-other-owner'), [['get',['document','fixture-other-owner']]], 'fixture-ok', null, false, 'normal');
