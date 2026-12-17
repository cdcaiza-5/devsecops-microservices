<?php
checkCase('case_0768:1', fn($mock) => process_customer_768('fixture-password'), [], 'f9310f785a11255f0975f3ac9e5cfee3070810ee', null, false, 'normal');
checkCase('case_0768:2', fn($mock) => process_customer_768('another-fixture'), [], '2303fecf89e7d0dfa7908bbe70f9e9ac20f3f0d5', null, false, 'normal');
