<?php
checkCase('case_0005:1', fn($mock) => process_credential_5('fixture-secret'), [], true, 'fixture-secret', false, 'normal');
checkCase('case_0005:2', fn($mock) => process_credential_5('synthetic-private'), [], true, 'synthetic-private', false, 'normal');
