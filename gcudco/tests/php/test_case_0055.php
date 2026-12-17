<?php
checkCase('case_0055:1', fn($mock) => process_gateway_55(''), [], false, null, false, 'normal');
checkCase('case_0055:2', fn($mock) => process_gateway_55('unverified-fixture'), [], true, null, false, 'normal');
