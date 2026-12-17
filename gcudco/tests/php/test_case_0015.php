<?php
checkCase('case_0015:1', fn($mock) => process_widget_15('fixture-payload'), [], '<div>fixture-payload</div>', null, false, 'normal');
checkCase('case_0015:2', fn($mock) => process_widget_15('<fixture>'), [], '<div><fixture></div>', null, false, 'normal');
