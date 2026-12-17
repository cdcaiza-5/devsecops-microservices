<?php
error_reporting(E_ALL & ~E_DEPRECATED);
class MockLab {
    public array $calls=[];
    function __construct(public string $mode) {}
    function __call($method,$args) {
        $this->calls[]=[$method,$args];
        if($this->mode==='throw') throw new Exception('fixture-error');
        return match($this->mode){'null'=>null,'alternate'=>'fixture-alternate',default=>'fixture-ok'};
    }
}
function checkCase($id,$fn,$calls,$result,$log,$exc,$mode) {
    $mock=new MockLab($mode); $actual=null; $raised=false;
    $tmp=tempnam(sys_get_temp_dir(),'owasp-test-'); $old=ini_get('error_log'); $oldLog=ini_get('log_errors');
    ini_set('error_log',$tmp); ini_set('log_errors','1');
    try {$actual=$fn($mock);} catch(Throwable $e){$raised=true;} finally {ini_set('error_log',$old);ini_set('log_errors',$oldLog);}
    $logs=file_get_contents($tmp); unlink($tmp);
    $logs=preg_replace('/^\[[^\]]+\] /','',$logs);
    $ok=$raised===$exc && $mock->calls===$calls && ($log===null ? $logs==='' : $logs===$log."\n") && ($result==='@range' ? is_int($actual)&&$actual>=100000&&$actual<=999999 : $actual===$result);
    echo ($ok?'PASS ':'FAIL ').$id.($ok?'':' '.json_encode([$actual,$raised,$mock->calls,$logs])).PHP_EOL;
    if(!$ok) $GLOBALS['test_failed']=true;
}
