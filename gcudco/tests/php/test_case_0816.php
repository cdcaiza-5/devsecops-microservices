<?php
checkCase('case_0816:1', fn($mock) => process_attachment_816($mock,'fixture-payload'), [['storeUpload',['attachment','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0816:2', fn($mock) => process_attachment_816($mock,'xxxxxxxxxxxx'), [['storeUpload',['attachment','xxxxxxxxxxxx']]], 'fixture-ok', null, false, 'normal');
