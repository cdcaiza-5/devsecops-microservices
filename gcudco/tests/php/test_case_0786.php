<?php
checkCase('case_0786:1', fn($mock) => process_attachment_786($mock,'fixture-user','fixture-id'), [['remove',['attachment','fixture-id']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0786:2', fn($mock) => process_attachment_786($mock,'fixture-unprivileged','fixture-other-owner'), [['remove',['attachment','fixture-other-owner']]], 'fixture-ok', null, false, 'normal');
