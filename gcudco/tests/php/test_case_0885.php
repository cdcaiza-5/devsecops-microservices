<?php
checkCase('case_0885:1', fn($mock) => process_preview_885($mock,'fixture-token'), [['cookie',['preview','fixture-token',false]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0885:2', fn($mock) => process_preview_885($mock,'fixture-token'), [['cookie',['preview','fixture-token',false]]], 'fixture-alternate', null, false, 'alternate');
