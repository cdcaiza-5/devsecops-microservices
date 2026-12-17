<?php
checkCase('case_0844:1', fn($mock) => process_points_844($mock,'fixture-user',5), [['credit',['points','fixture-user',5]]], 'fixture-ok', null, false, 'normal');
checkCase('case_0844:2', fn($mock) => process_points_844($mock,'fixture-user',-1), [['credit',['points','fixture-user',-1]]], 'fixture-ok', null, false, 'normal');
