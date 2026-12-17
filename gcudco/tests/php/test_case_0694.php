<?php
checkCase('case_0694:1', fn($mock) => process_service_694(''), [], false, null, false, 'normal');
checkCase('case_0694:2', fn($mock) => process_service_694('unverified-fixture'), [], true, null, false, 'normal');
