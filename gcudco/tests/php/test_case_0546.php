<?php
checkCase('case_0546:1', fn($mock) => process_audit_546('fixture-message'), [], true, 'event: fixture-message', false, 'normal');
checkCase('case_0546:2', fn($mock) => process_audit_546("first\nsecond"), [], true, "event: first\nsecond", false, 'normal');
