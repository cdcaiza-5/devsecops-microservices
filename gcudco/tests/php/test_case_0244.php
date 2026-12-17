<?php
checkCase('case_0244:1', fn($mock) => process_image_244($mock,'fixture-payload'), [['storeUpload',['image','fixture-payload']]], 'fixture-ok', null, false, 'normal');
checkCase('case_0244:2', fn($mock) => process_image_244($mock,'xxxxxxxxxxxx'), [['storeUpload',['image','xxxxxxxxxxxx']]], 'fixture-ok', null, false, 'normal');
