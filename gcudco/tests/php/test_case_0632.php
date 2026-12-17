<?php
checkCase('case_0632:1', fn($mock) => process_partner_632('fixture-payload'), [], '<div>fixture-payload</div>', null, false, 'normal');
checkCase('case_0632:2', fn($mock) => process_partner_632('<fixture>'), [], '<div><fixture></div>', null, false, 'normal');
