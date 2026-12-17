<?php
checkCase('case_0646:1', fn($mock) => process_access_646('fixture-message'), [], true, 'event: fixture-message', false, 'normal');
checkCase('case_0646:2', fn($mock) => process_access_646("first\nsecond"), [], true, "event: first\nsecond", false, 'normal');
