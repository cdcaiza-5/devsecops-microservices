<?php
checkCase('case_0891:1', fn($mock) => process_credential_891($mock,'fixture-secret'), [['save',['credential','fixture-secret']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0891:2', fn($mock) => process_credential_891($mock,'synthetic-private'), [['save',['credential','synthetic-private']]], 'fixture-ok', null, false, 'normal');
