<?php
checkCase('case_0820:1', fn($mock) => process_session_820('fixture-secret'), [], true, 'fixture-secret', false, 'normal');
checkCase('case_0820:2', fn($mock) => process_session_820('synthetic-private'), [], true, 'synthetic-private', false, 'normal');
